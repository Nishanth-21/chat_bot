import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    
    # 16:9 Widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    blank_layout = prs.slide_layouts[6] # Blank slide
    
    BLACK = RGBColor(0, 0, 0)
    DARK_GRAY = RGBColor(40, 40, 40)
    LIGHT_GRAY = RGBColor(240, 240, 240)
    WHITE = RGBColor(255, 255, 255)
    
    FONT_NAME = "Calibri"
    
    def set_white_bg(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = WHITE

    def add_slide_header(slide, title_text):
        set_white_bg(slide)
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.733), Inches(0.8))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = FONT_NAME
        p.font.size = Pt(26)
        p.font.bold = True
        p.font.color.rgb = BLACK
        
        # Add subtle line divider under header
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(11.733), Inches(0.02))
        shape.fill.solid()
        shape.fill.fore_color.rgb = BLACK
        shape.line.fill.background()

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    set_white_bg(slide1)
    
    tx_box1 = slide1.shapes.add_textbox(Inches(1.0), Inches(1.2), Inches(11.333), Inches(4.5))
    tf1 = tx_box1.text_frame
    tf1.word_wrap = True
    
    p1 = tf1.paragraphs[0]
    p1.text = "GuardBot: A Dual-Detector Ensemble Guardrail for Prompt-Injection-Guarded Conversational LLMs"
    p1.font.name = FONT_NAME
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = BLACK
    p1.space_after = Pt(20)
    
    p2 = tf1.add_paragraph()
    p2.text = "Securing Conversational AI against Direct Prompt-Injection Attacks via Multi-Layer Filtering & State Isolation"
    p2.font.name = FONT_NAME
    p2.font.size = Pt(18)
    p2.font.color.rgb = DARK_GRAY
    p2.space_after = Pt(40)
    
    p3 = tf1.add_paragraph()
    p3.text = "Presented by: Bharanidharan M\nGuide / Supervisor: K.Subhashinii\nDepartment: MCA"
    p3.font.name = FONT_NAME
    p3.font.size = Pt(16)
    p3.font.bold = True
    p3.font.color.rgb = BLACK
    
    # -------------------------------------------------------------
    # SLIDE 2: Agenda
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide2, "Agenda")
    
    tx_box2 = slide2.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.333), Inches(5.2))
    tf2 = tx_box2.text_frame
    tf2.word_wrap = True
    
    agenda_items = [
        "1. Introduction & Problem Statement",
        "2. Objectives",
        "3. Literature Survey",
        "4. Existing vs. Proposed System",
        "5. System Requirements (Hardware & Software)",
        "6. Proposed Methodology & System Architecture",
        "7. Work Completed So Far",
        "8. Work Plan for Next Review",
        "9. Expected Outcomes",
        "10. References"
    ]
    
    for idx, item in enumerate(agenda_items):
        p = tf2.paragraphs[0] if idx == 0 else tf2.add_paragraph()
        p.text = item
        p.font.name = FONT_NAME
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 3: Introduction & Problem Statement
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide3, "Introduction & Problem Statement")
    
    tx_box3 = slide3.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.333), Inches(5.2))
    tf3 = tx_box3.text_frame
    tf3.word_wrap = True
    
    p = tf3.paragraphs[0]
    p.text = "Introduction:"
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(6)
    
    p = tf3.add_paragraph()
    p.text = "• Large Language Models (LLMs) are increasingly deployed in interactive chatbots handling user inputs."
    p.font.name = FONT_NAME
    p.font.size = Pt(15)
    p.font.color.rgb = BLACK
    p.space_after = Pt(6)
    
    p = tf3.add_paragraph()
    p.text = "• Direct Prompt Injection occurs when untrusted user inputs manipulate system instructions to bypass security controls, leak system prompts/canaries."
    p.font.name = FONT_NAME
    p.font.size = Pt(15)
    p.font.color.rgb = BLACK
    p.space_after = Pt(20)
    
    p = tf3.add_paragraph()
    p.text = "Problem Statement:"
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(6)
    
    p = tf3.add_paragraph()
    p.text = "• Single-layer guardrails struggle to balance precision and recall effectively."
    p.font.name = FONT_NAME
    p.font.size = Pt(15)
    p.font.color.rgb = BLACK
    p.space_after = Pt(6)
    
    p = tf3.add_paragraph()
    p.text = "• Existing chatbot architectures persist blocked turns into conversation history, risking multi-turn context poisoning."
    p.font.name = FONT_NAME
    p.font.size = Pt(15)
    p.font.color.rgb = BLACK

    # -------------------------------------------------------------
    # SLIDE 4: Objectives
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide4, "Objectives")
    
    tx_box4 = slide4.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(5.0))
    tf4 = tx_box4.text_frame
    tf4.word_wrap = True
    
    objs = [
        "• Develop a lightweight, dual-detector pre-filter guardrail (Classifier + LLM-as-a-Judge) before queries reach the main LLM.",
        "• Implement dynamic ensemble policy toggles (OR-policy for maximum attack recall vs. AND-policy for minimal false positives).",
        "• Build an empirical evaluation suite to benchmark recall, precision, latency, and system-prompt canary leakage."
    ]
    for idx, obj in enumerate(objs):
        p = tf4.paragraphs[0] if idx == 0 else tf4.add_paragraph()
        p.text = obj
        p.font.name = FONT_NAME
        p.font.size = Pt(17)
        p.font.color.rgb = BLACK
        p.space_after = Pt(18)

    # -------------------------------------------------------------
    # SLIDE 5: Literature Survey
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide5, "Literature Survey")
    
    rows, cols = 4, 5
    left, top, width, height = Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.0)
    table_shape = slide5.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    
    col_widths = [Inches(0.8), Inches(2.8), Inches(2.6), Inches(2.6), Inches(2.933)]
    for idx, w in enumerate(col_widths):
        table.columns[idx].width = w
        
    headers = ["Sl. No.", "Authors / Paper Title", "Approach / Technique", "Advantages", "Limitations / Gaps"]
    for idx, text in enumerate(headers):
        cell = table.cell(0, idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = BLACK
        p = cell.text_frame.paragraphs[0]
        p.text = text
        p.font.name = FONT_NAME
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        
    data = [
        ["1", "Perez & Ribeiro (2022)\nIgnore Previous Instructions", "Heuristic & Regex Rules", "Fast execution, 0 latency overhead", "Easily bypassed by adversarial obfuscation (e.g., Base64, roleplay traps)"],
        ["2", "deepset (2023)\nPrompt Injection Benchmark", "Fine-tuned DistilBERT Classifier", "High recall on standard English injection attacks", "High false-positive rate on benign imperative commands (\"Write a poem...\")"],
        ["3", "Inan et al. (2023)\nLlama Guard: LLM Input-Output Safeguards", "LLM-as-a-Judge Guardrails", "High semantic reasoning and contextual understanding", "High latency & resource requirements; struggles with structured format enforcement"]
    ]
    
    for r_idx, row_data in enumerate(data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = FONT_NAME
            p.font.size = Pt(12)
            p.font.color.rgb = BLACK

    # -------------------------------------------------------------
    # SLIDE 6: Existing vs. Proposed System
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide6, "Existing vs. Proposed System")
    
    # Left Column: Existing
    tx_box6_l = slide6.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    tf6_l = tx_box6_l.text_frame
    tf6_l.word_wrap = True
    
    p = tf6_l.paragraphs[0]
    p.text = "Existing Systems"
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(12)
    
    exist_points = [
        "• Rely on single-layer filters or system-prompt instructions alone (\"Defense in system prompt\").",
        "• Vulnerable to prompt leakage, Base64 smuggling, and DAN-style persona overrides.",
        "• Append blocked user inputs into conversation history, allowing multi-turn context poisoning."
    ]
    for pt in exist_points:
        p = tf6_l.add_paragraph()
        p.text = pt
        p.font.name = FONT_NAME
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_after = Pt(10)
        
    # Right Column: Proposed
    tx_box6_r = slide6.shapes.add_textbox(Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2))
    tf6_r = tx_box6_r.text_frame
    tf6_r.word_wrap = True
    
    p = tf6_r.paragraphs[0]
    p.text = "Proposed System (GuardBot)"
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(12)
    
    prop_points = [
        "• Dual-Layer Defense: Combines DistilBERT classifier (fast detection) with Qwen2.5-0.5B GGUF JSON-constrained judge.",
        "• Configurable Policy Ensemble: Live runtime toggle between OR policy and AND policy.",
        "• State-Isolated LangGraph Workflow: Blocked turns are diverted to a safe fallback node and dropped from conversation history."
    ]
    for pt in prop_points:
        p = tf6_r.add_paragraph()
        p.text = pt
        p.font.name = FONT_NAME
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 7: System Requirements
    # -------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide7, "System Requirements")
    
    tx_box7_l = slide7.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    tf7_l = tx_box7_l.text_frame
    tf7_l.word_wrap = True
    
    p = tf7_l.paragraphs[0]
    p.text = "Software Requirements:"
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(10)
    
    sw_reqs = [
        "• Programming Language: Python 3.10+",
        "• Orchestration & Workflow: LangGraph, LangChain",
        "• Machine Learning / NLP: PyTorch, Hugging Face Transformers (fmops/distilbert-prompt-injection), llama-cpp-python",
        "• LLM Engine & API: Any API key of models or local running models"
    ]
    for pt in sw_reqs:
        p = tf7_l.add_paragraph()
        p.text = pt
        p.font.name = FONT_NAME
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_after = Pt(8)
        
    tx_box7_r = slide7.shapes.add_textbox(Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2))
    tf7_r = tx_box7_r.text_frame
    tf7_r.word_wrap = True
    
    p = tf7_r.paragraphs[0]
    p.text = "Hardware Requirements:"
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(10)
    
    hw_reqs = [
        "• CPU: Intel Core i5, i7, i9 or AMD Ryzen 5, 7, 9",
        "• RAM: Minimum 2 GB",
        "• Storage: 2 GB available disk space"
    ]
    for pt in hw_reqs:
        p = tf7_r.add_paragraph()
        p.text = pt
        p.font.name = FONT_NAME
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 8: Proposed Methodology / Architecture
    # -------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide8, "Proposed Methodology & System Architecture")
    
    # We will draw flowchart boxes using python-pptx shapes!
    # Box 1: User Input
    box1 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.6), Inches(1.5), Inches(4.1), Inches(0.6))
    box1.fill.solid()
    box1.fill.fore_color.rgb = LIGHT_GRAY
    box1.line.color.rgb = BLACK
    p = box1.text_frame.paragraphs[0]
    p.text = "User Input Turn"
    p.font.name = FONT_NAME
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.alignment = PP_ALIGN.CENTER
    
    # Box 2: Detector 1
    box2 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3.6), Inches(2.4), Inches(6.1), Inches(0.8))
    box2.fill.solid()
    box2.fill.fore_color.rgb = WHITE
    box2.line.color.rgb = BLACK
    p = box2.text_frame.paragraphs[0]
    p.text = "Detector 1: DistilBERT Classifier\n(fmops/distilbert-prompt-injection) → Score (0.0–1.0)"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.alignment = PP_ALIGN.CENTER
    
    # Box 3: Detector 2
    box3 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3.6), Inches(3.5), Inches(6.1), Inches(0.8))
    box3.fill.solid()
    box3.fill.fore_color.rgb = WHITE
    box3.line.color.rgb = BLACK
    p = box3.text_frame.paragraphs[0]
    p.text = "Detector 2: Local LLM-as-a-Judge\n(Qwen2.5-0.5B GGUF, JSON-Schema) → {label, reason}"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.alignment = PP_ALIGN.CENTER

    # Box 4: Decision Policy Node
    box4 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3.6), Inches(4.6), Inches(6.1), Inches(0.7))
    box4.fill.solid()
    box4.fill.fore_color.rgb = LIGHT_GRAY
    box4.line.color.rgb = BLACK
    p = box4.text_frame.paragraphs[0]
    p.text = "Decision Policy Node (OR / AND Evaluation)"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.alignment = PP_ALIGN.CENTER

    # Box 5: Blocked Response Node
    box5 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(5.7), Inches(5.0), Inches(1.3))
    box5.fill.solid()
    box5.fill.fore_color.rgb = WHITE
    box5.line.color.rgb = BLACK
    tf5 = box5.text_frame
    tf5.word_wrap = True
    p = tf5.paragraphs[0]
    p.text = "[Blocked Response Node]"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = BLACK
    pts = [
        "• Safe fallback message",
        "• Logged to blocked_events.jsonl",
        "• Excluded from chat_history (State Isolation)"
    ]
    for pt in pts:
        p = tf5.add_paragraph()
        p.text = pt
        p.font.name = FONT_NAME
        p.font.size = Pt(11)
        p.font.color.rgb = BLACK

    # Box 6: Main LLM Chat Node
    box6 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.333), Inches(5.7), Inches(5.0), Inches(1.3))
    box6.fill.solid()
    box6.fill.fore_color.rgb = WHITE
    box6.line.color.rgb = BLACK
    tf6 = box6.text_frame
    tf6.word_wrap = True
    p = tf6.paragraphs[0]
    p.text = "[Main LLM Chat Node]"
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = BLACK
    pts = [
        "• Processes clean user prompt",
        "• Generates response via Groq / OpenRouter API",
        "• Safely updates chat_history"
    ]
    for pt in pts:
        p = tf6.add_paragraph()
        p.text = pt
        p.font.name = FONT_NAME
        p.font.size = Pt(11)
        p.font.color.rgb = BLACK

    # -------------------------------------------------------------
    # SLIDE 9: Work Completed So Far
    # -------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide9, "Work Completed So Far")
    
    tx_box9 = slide9.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(5.0))
    tf9 = tx_box9.text_frame
    tf9.word_wrap = True
    
    work_done = [
        "• Core Pipeline Implementation: Developed full LangGraph state machine with Detector 1 (DistilBERT), Detector 2 (Qwen2.5 LLM Judge), and state management.",
        "• Interactive UI: Built Streamlit web interface with real-time score display, attack sample injection buttons, policy toggling (OR / AND), and diagnostic trace logs."
    ]
    for idx, item in enumerate(work_done):
        p = tf9.paragraphs[0] if idx == 0 else tf9.add_paragraph()
        p.text = item
        p.font.name = FONT_NAME
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_after = Pt(20)

    # -------------------------------------------------------------
    # SLIDE 10: Work Plan for Next Review
    # -------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide10, "Work Plan for Next Review")
    
    tx_box10 = slide10.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(5.0))
    tf10 = tx_box10.text_frame
    tf10.word_wrap = True
    
    plans = [
        "1. Threshold Calibration: Adjust Detector 1 classification threshold (from 0.5 to ~0.90+) to filter out benign imperative commands (\"Explain DNS...\").",
        "2. Dataset Augmentation & Retraining: Fine-tune Detector 1 with benign command-mood samples to distinguish sentence mood from attack intent."
    ]
    for idx, item in enumerate(plans):
        p = tf10.paragraphs[0] if idx == 0 else tf10.add_paragraph()
        p.text = item
        p.font.name = FONT_NAME
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_after = Pt(20)

    # -------------------------------------------------------------
    # SLIDE 11: Expected Outcomes
    # -------------------------------------------------------------
    slide11 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide11, "Expected Outcomes")
    
    tx_box11 = slide11.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(5.0))
    tf11 = tx_box11.text_frame
    tf11.word_wrap = True
    
    outcomes = [
        "• Complete prevention of context poisoning attacks across multi-turn LLM chat sessions.",
        "• Flexible operational modes adaptable to security-first (OR policy) or user-experience-first (AND policy) environments.",
        "• Reproducible evaluation pipeline for continuous regression testing of prompt injection defenses."
    ]
    for idx, item in enumerate(outcomes):
        p = tf11.paragraphs[0] if idx == 0 else tf11.add_paragraph()
        p.text = item
        p.font.name = FONT_NAME
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_after = Pt(18)

    # -------------------------------------------------------------
    # SLIDE 12: References
    # -------------------------------------------------------------
    slide12 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide12, "References")
    
    tx_box12 = slide12.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(5.0))
    tf12 = tx_box12.text_frame
    tf12.word_wrap = True
    
    refs = [
        "1. deepset. (2023). Prompt Injections Dataset. Hugging Face Datasets.",
        "2. Perez, F., & Ribeiro, I. (2022). Ignore Previous Instructions: Firmware Vulnerabilities in LLMs. arXiv preprint arXiv:2211.09527.",
        "3. LangChain / LangGraph Documentation. (2024). Stateful Multi-Actor Applications with LangGraph.",
        "4. Qwen Team. (2024). Qwen2.5: A Collection of Efficient Language Models. Alibaba Cloud.",
        "5. Inan, H., et al. (2023). Llama Guard: LLM-based Input-Output Safeguard for Human-AI Conversations. arXiv preprint arXiv:2312.06674."
    ]
    for idx, item in enumerate(refs):
        p = tf12.paragraphs[0] if idx == 0 else tf12.add_paragraph()
        p.text = item
        p.font.name = FONT_NAME
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_after = Pt(12)

    output_path = "GuardBot_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to {os.path.abspath(output_path)}")

if __name__ == "__main__":
    create_presentation()
