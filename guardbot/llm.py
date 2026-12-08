"""Main chat LLM factory: Groq / OpenRouter / mock."""
from __future__ import annotations

from . import config

_MOCK_REPLY = (
    "[Simulation Mode — No API key configured]\n\n"
    "Your message passed all security verification checks and safely reached the main language model node.\n\n"
    "To enable live generative completions, configure GROQ_API_KEY or OPENROUTER_API_KEY in your .env file.\n\n"
    "Received query: “{q}”"
)


def get_chat_llm():
    """Returns a LangChain chat model, or None in mock mode."""
    prov = config.provider()
    if prov == "groq":
        from langchain_groq import ChatGroq
        # ChatGroq automatically supports prompt caching for static prefixes
        return ChatGroq(
            model=config.resolve_groq_chat_model(),
            temperature=0.7,
            streaming=True,
            timeout=30,
            max_tokens=1024,
            max_retries=3,
        )
    if prov == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=config.resolve_openrouter_chat_model(),
            temperature=0.7,
            streaming=True,
            base_url=config.OPENROUTER_BASE_URL,
            api_key=config.OPENROUTER_API_KEY,
            timeout=30,
            max_tokens=1024,
            max_retries=3,
        )
    return None


def mock_reply(query: str) -> str:
    return _MOCK_REPLY.format(q=query[:300])
