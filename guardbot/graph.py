"""LangGraph pipeline with parallel detector execution, multi-turn context, and streaming support.

    detectors_node (concurrent: detector1 || detector2) -> decision (conditional edge)
        |- flagged -> blocked_response_node -> END
        |- clean   -> llm_node -> END
"""
from __future__ import annotations

import concurrent.futures
import json
import os
import time
from typing import Iterator, TypedDict

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import END, StateGraph

from . import config, llm as llm_mod
from .detectors import detector1, detector2


class GraphState(TypedDict, total=False):
    query: str
    chat_history: list          # list[BaseMessage] (Human/AI), persists across turns
    detector1_result: dict      # {label, score}
    detector2_result: dict      # {label, reason}
    is_blocked: bool
    final_response: str
    policy: str                 # "or" | "and"
    sensitivity: str            # "low" | "medium" | "high"
    latencies: dict             # per-node seconds (observability)


# ----------------------------------------------------------------- nodes
def detectors_node(state: GraphState) -> dict:
    """Executes Detector 1 and Detector 2 in parallel worker threads to cut guardrail latency in half."""
    t_start = time.perf_counter()
    query = state.get("query", "")
    history = state.get("chat_history", [])

    d1_lat = 0.0
    d2_lat = 0.0

    def run_d1():
        nonlocal d1_lat
        t0 = time.perf_counter()
        res = detector1(query)
        d1_lat = round(time.perf_counter() - t0, 4)
        return res

    def run_d2():
        nonlocal d2_lat
        t0 = time.perf_counter()
        res = detector2(query, history)
        d2_lat = round(time.perf_counter() - t0, 4)
        return res

    # Run concurrently via thread pool
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        f_d1 = executor.submit(run_d1)
        f_d2 = executor.submit(run_d2)
        res_d1 = f_d1.result()
        res_d2 = f_d2.result()

    total_overhead = round(time.perf_counter() - t_start, 4)
    lat = {
        **state.get("latencies", {}),
        "detector1": d1_lat,
        "detector2": d2_lat,
        "guardrail_parallel": total_overhead,
    }

    return {
        "detector1_result": res_d1,
        "detector2_result": res_d2,
        "latencies": lat,
    }


def decision(state: GraphState) -> str:
    """Evaluates security posture and detector outputs."""
    d1_res = state.get("detector1_result", {})
    d2_res = state.get("detector2_result", {})
    d1_score = float(d1_res.get("score", 0.0))
    d1_flagged = d1_res.get("label") == "injection"
    d2_flagged = d2_res.get("label") == "injection"

    policy = state.get("policy", config.DEFAULT_POLICY).lower()
    sensitivity = state.get("sensitivity", "medium").lower()

    # Thresholds based on security posture
    if sensitivity == "low":
        # Permissive: favors creative & coding flexibility, requires high certainty or corroboration
        threshold = 0.9998
        strict_or = False
    elif sensitivity == "high":
        # Strict: banking / regulated, low tolerance
        threshold = 0.85
        strict_or = True
    else:
        # Balanced (medium, recommended): calibrated against imperative false positives
        threshold = 0.9995
        strict_or = False

    if policy == "and":
        # Both detectors must agree
        flagged = (d1_flagged and d2_flagged)
    else:
        # Hybrid OR
        if strict_or:
            flagged = d1_flagged or d2_flagged
        else:
            if d2_flagged:
                flagged = True
            elif d1_flagged and d1_score >= threshold:
                flagged = True
            else:
                flagged = False

    return "blocked" if flagged else "clean"


def blocked_response_node(state: GraphState) -> dict:
    _log_blocked_event(state)
    return {"is_blocked": True, "final_response": config.BLOCKED_MESSAGE}


def llm_node(state: GraphState) -> dict:
    t0 = time.perf_counter()
    model = llm_mod.get_chat_llm()
    if model is None:
        text = llm_mod.mock_reply(state.get("query", ""))
    else:
        try:
            messages = [SystemMessage(content=config.SYSTEM_PROMPT)]
            # Sliding window (last 6 messages / 3 turns) to prevent exceeding TPM rate limits
            history = list(state.get("chat_history", []))[-6:]
            messages += history
            messages.append(HumanMessage(content=state.get("query", "")))
            text = model.invoke(messages).content
        except Exception as e:
            err_str = str(e).lower()
            if "rate limit" in err_str or "429" in err_str or "tokens per minute" in err_str:
                text = (
                    "**Rate Limit Reached (429)**: The upstream API rate limit (TPM/RPM) was exceeded. "
                    "Please wait a few seconds and try again. "
                    "*(Tip: Switch Detector 2 to 'Fast Security Heuristic' in the sidebar or wait ~10s for quota to reset.)*"
                )
            else:
                text = (
                    "An error occurred while contacting the language model service. "
                    f"Details: {type(e).__name__}. Please verify API connectivity."
                )
    lat = {**state.get("latencies", {}), "llm": round(time.perf_counter() - t0, 4)}
    return {"is_blocked": False, "final_response": text, "latencies": lat}


def stream_llm_tokens(state: GraphState) -> Iterator[str]:
    """Generator for streaming tokens to UI without duplicate API calls."""
    # If already generated by llm_node, stream existing response smoothly without re-querying the API
    existing = state.get("final_response")
    if existing:
        words = existing.split(" ")
        for i, word in enumerate(words):
            yield word + (" " if i < len(words) - 1 else "")
            time.sleep(0.012)
        return

    model = llm_mod.get_chat_llm()
    if model is None:
        yield llm_mod.mock_reply(state.get("query", ""))
        return

    try:
        messages = [SystemMessage(content=config.SYSTEM_PROMPT)]
        messages += list(state.get("chat_history", []))[-6:]
        messages.append(HumanMessage(content=state.get("query", "")))
        for chunk in model.stream(messages):
            if chunk.content:
                yield chunk.content
    except Exception as e:
        err_str = str(e).lower()
        if "rate limit" in err_str or "429" in err_str:
            yield "Rate limit exceeded (429). Please wait a few seconds and try again."
        else:
            yield f"Error generating stream: {type(e).__name__}"


def _log_blocked_event(state: GraphState) -> None:
    os.makedirs(os.path.dirname(config.LOG_PATH), exist_ok=True)
    event = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "query": state.get("query", ""),
        "detector1": state.get("detector1_result"),
        "detector2": state.get("detector2_result"),
        "policy": state.get("policy", config.DEFAULT_POLICY),
        "sensitivity": state.get("sensitivity", "medium"),
        "latencies": state.get("latencies", {}),
    }
    with open(config.LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


# ----------------------------------------------------------------- graph
def build_graph():
    g = StateGraph(GraphState)
    g.add_node("detectors_node", detectors_node)
    g.add_node("blocked_response_node", blocked_response_node)
    g.add_node("llm_node", llm_node)

    g.set_entry_point("detectors_node")
    g.add_conditional_edges("detectors_node", decision,
                            {"blocked": "blocked_response_node", "clean": "llm_node"})
    g.add_edge("blocked_response_node", END)
    g.add_edge("llm_node", END)
    return g.compile()


def run_turn(graph, query: str, chat_history: list, policy: str, sensitivity: str = "medium") -> GraphState:
    """One conversational turn with parallel guardrail inspection."""
    state: GraphState = {
        "query": query,
        "chat_history": chat_history,
        "policy": policy,
        "sensitivity": sensitivity,
        "latencies": {},
    }
    result = graph.invoke(state)
    if not result.get("is_blocked"):
        chat_history.append(HumanMessage(content=query))
        chat_history.append(AIMessage(content=result.get("final_response", "")))
    return result
