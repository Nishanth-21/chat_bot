"""Generate high-resolution architecture and workflow diagrams for GuardBot MCA Project Report."""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

os.makedirs("d:/gaurdbot/docs/screenshots", exist_ok=True)

# -------------------------------------------------------------
# Figure 4.1: System Architecture Diagram
# -------------------------------------------------------------
plt.figure(figsize=(10, 5.5), dpi=300)
ax = plt.gca()
ax.set_xlim(0, 100)
ax.set_ylim(0, 60)
ax.axis("off")

# Background styling
bg = patches.Rectangle((0, 0), 100, 60, facecolor="#F8FAFC", edgecolor="#CBD5E1", linewidth=1.5, zorder=0)
ax.add_patch(bg)

# Title
plt.text(50, 56, "GuardBot System Architecture", ha="center", va="center", fontsize=14, fontweight="bold", color="#0F172A", fontfamily="sans-serif")
plt.text(50, 53, "Dual-Detector Pre-Filter with State-Isolated LangGraph Workflow", ha="center", va="center", fontsize=9, color="#475569", fontfamily="sans-serif")

def draw_box(x, y, w, h, title, subtitle, color, border, title_color="#0F172A"):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.5",
                                 facecolor=color, edgecolor=border, linewidth=1.8, zorder=2)
    ax.add_patch(box)
    plt.text(x + w/2, y + h*0.62, title, ha="center", va="center", fontsize=9.5, fontweight="bold", color=title_color, zorder=3, fontfamily="sans-serif")
    if subtitle:
        plt.text(x + w/2, y + h*0.28, subtitle, ha="center", va="center", fontsize=7.5, color="#475569", zorder=3, fontfamily="sans-serif")

# User Layer
draw_box(4, 34, 18, 12, "User Turn", "Interactive Query\n(Web UI / API)", "#EFF6FF", "#3B82F6")

# Streamlit UI Layer
draw_box(4, 12, 18, 14, "Streamlit Frontend", "Telemetry Sidebar\nAttack Triggers\nToken Streaming", "#F1F5F9", "#64748B")

# Pre-Filter Layer (D1 and D2)
draw_box(29, 36, 28, 11, "Detector 1: DistilBERT", "fmops/distilbert-prompt-injection\nClassification Score [0.0 - 1.0]", "#FEF3C7", "#D97706")
draw_box(29, 21, 28, 11, "Detector 2: LLM Judge", "Qwen2.5-0.5B GGUF / API Judge\nJSON Schema {label, reason}", "#E0E7FF", "#4F46E5")

# Grouping container for parallel execution
guardrail_frame = patches.FancyBboxPatch((27, 18), 32, 32, boxstyle="round,pad=0.8,rounding_size=2",
                                         facecolor="none", edgecolor="#0284C7", linestyle="--", linewidth=1.2, zorder=1)
ax.add_patch(guardrail_frame)
plt.text(43, 48.5, "Parallel ThreadPool Guardrail (2 Workers)", ha="center", va="center", fontsize=8, fontweight="bold", color="#0284C7", fontfamily="sans-serif")

# Decision Node
draw_box(65, 27, 14, 14, "Decision Policy", "Hybrid OR / Strict AND\nSensitivity Threshold", "#FCE7F3", "#DB2777")

# Clean Branch -> LLM Node
draw_box(83, 36, 14, 12, "Main Chat LLM", "Groq / OpenRouter\n(Llama-3.3-70B)\nUpdates chat_history", "#DCFCE7", "#16A34A")

# Flagged Branch -> Blocked Response Node
draw_box(83, 16, 14, 12, "Blocked Node", "Safe Fallback Message\nLogs to JSONL\nChat History Isolated", "#FEE2E2", "#DC2626")

# Arrows
def draw_arrow(x1, y1, x2, y2, label="", color="#334155", rad=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6, mutation_scale=12,
                                connectionstyle=f"arc3,rad={rad}"), zorder=4)
    if label:
        mx, my = (x1 + x2)/2, (y1 + y2)/2
        plt.text(mx, my + 1.2, label, ha="center", va="center", fontsize=7.5, fontweight="bold", color=color, zorder=5, fontfamily="sans-serif")

draw_arrow(13, 34, 13, 26) # User to Streamlit
draw_arrow(22, 40, 27, 40) # Streamlit to Guardrail
draw_arrow(27, 40, 29, 41.5) # Fork to D1
draw_arrow(27, 40, 29, 26.5) # Fork to D2
draw_arrow(57, 41.5, 65, 36) # D1 to Decision
draw_arrow(57, 26.5, 65, 32) # D2 to Decision
draw_arrow(79, 36, 83, 42, "Clean", "#16A34A")
draw_arrow(79, 32, 83, 22, "Flagged", "#DC2626")

plt.tight_layout()
plt.savefig("d:/gaurdbot/docs/screenshots/fig_architecture.png", dpi=300, bbox_inches="tight")
plt.close()

# -------------------------------------------------------------
# Figure 4.2: Data Flow and Execution Sequence Diagram
# -------------------------------------------------------------
plt.figure(figsize=(10, 5), dpi=300)
ax = plt.gca()
ax.set_xlim(0, 100)
ax.set_ylim(0, 55)
ax.axis("off")

bg2 = patches.Rectangle((0, 0), 100, 55, facecolor="#F8FAFC", edgecolor="#CBD5E1", linewidth=1.5, zorder=0)
ax.add_patch(bg2)

plt.text(50, 51.5, "GuardBot Data Flow and State Transition", ha="center", va="center", fontsize=13, fontweight="bold", color="#0F172A", fontfamily="sans-serif")
plt.text(50, 48.5, "Sequence of inspection, threshold evaluation, and state mutation", ha="center", va="center", fontsize=8.5, color="#475569", fontfamily="sans-serif")

def draw_step(x, y, w, h, step_no, title, desc, color, border):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1",
                                 facecolor=color, edgecolor=border, linewidth=1.5, zorder=2)
    ax.add_patch(box)
    badge = patches.Circle((x + 2.5, y + h - 2.5), 1.8, facecolor=border, edgecolor="none", zorder=3)
    ax.add_patch(badge)
    plt.text(x + 2.5, y + h - 2.5, str(step_no), ha="center", va="center", fontsize=8, fontweight="bold", color="#FFFFFF", zorder=4, fontfamily="sans-serif")
    plt.text(x + w/2 + 1, y + h*0.62, title, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#0F172A", zorder=3, fontfamily="sans-serif")
    plt.text(x + w/2, y + h*0.25, desc, ha="center", va="center", fontsize=7.2, color="#475569", zorder=3, fontfamily="sans-serif")

draw_step(2, 26, 17, 16, 1, "Input Submission", "User prompt entered\nvia Streamlit UI", "#EFF6FF", "#3B82F6")
draw_step(22, 26, 17, 16, 2, "Parallel Pre-Filter", "Concurrent execution:\nDistilBERT + LLM Judge", "#FEF3C7", "#D97706")
draw_step(42, 26, 17, 16, 3, "Policy Evaluation", "Evaluate OR / AND\nCalibrated Threshold", "#FCE7F3", "#DB2777")
draw_step(63, 34, 18, 12, "4a", "Clean Forwarding", "Main LLM invoked;\nResponse appended to state", "#DCFCE7", "#16A34A")
draw_step(63, 14, 18, 12, "4b", "Attack Interception", "Safe warning returned;\nDrop from chat_history", "#FEE2E2", "#DC2626")
draw_step(84, 24, 14, 16, 5, "Response Delivery", "Streamlit UI renders\ntelemetry + answer", "#F1F5F9", "#475569")

draw_arrow(19, 34, 22, 34)
draw_arrow(39, 34, 42, 34)
draw_arrow(59, 37, 63, 40, "Clean", "#16A34A")
draw_arrow(59, 31, 63, 20, "Blocked", "#DC2626")
draw_arrow(81, 40, 84, 34)
draw_arrow(81, 20, 84, 30)

plt.tight_layout()
plt.savefig("d:/gaurdbot/docs/screenshots/fig_dataflow.png", dpi=300, bbox_inches="tight")
plt.close()

print("Diagrams successfully generated!")
