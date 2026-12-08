# 📊 GuardBot PPT Slide Content Draft
*Design Specification: Plain White Background | Font Color: Black*

---

### **Slide 1: Title Slide**
* **Title:** GuardBot: A Dual-Detector Ensemble Guardrail for Prompt-Injection-Guarded Conversational LLMs
* **Subtitle:** Securing Conversational AI against Direct Prompt-Injection Attacks via Multi-Layer Filtering & State Isolation
* **Presented by:** [Bharanidharan M]
* **Guide / Supervisor:** [K.Subhashinii]
* **Department & Institution:** [MCA]

---

### **Slide 2: Agenda**
1. Introduction & Problem Statement
2. Objectives
3. Literature Survey
4. Existing vs. Proposed System
5. System Requirements (Hardware & Software)
6. Proposed Methodology & System Architecture
7. Work Completed So Far
8. Work Plan for Next Review
9. Expected Outcomes
10. References

---

### **Slide 3: Introduction & Problem Statement**
* **Introduction:**
  * Large Language Models (LLMs) are increasingly deployed in interactive chatbots handling user inputs.
  * Direct Prompt Injection occurs when untrusted user inputs manipulate system instructions to bypass security controls, leak system prompts/canaries,.
* **Problem Statement:**
  * Single-layer guardrails struggle to balance 
  * Existing chatbot architectures persist blocked turns into conversation history, risking multi-turn context poisoning.

---

### **Slide 4: Objectives**
* Develop a lightweight, dual-detector pre-filter guardrail (Classifier + LLM-as-a-Judge) before queries reach the main LLM.
* Implement dynamic ensemble policy toggles (**OR-policy** for maximum attack recall vs. **AND-policy** for minimal false positives).

* Build an empirical evaluation suite to benchmark recall, precision, latency, and system-prompt canary leakage.

---

### **Slide 5: Literature Survey**

| Sl. No. | Authors / Paper Title | Approach / Technique | Advantages | Limitations / Gaps |
|---|---|---|---|---|
| 1 | Perez & Ribeiro (2022) *Ignore Previous Instructions* | Heuristic & Regex Rules | Fast execution, 0 latency overhead | Easily bypassed by adversarial obfuscation (e.g., Base64, roleplay traps) |
| 2 | deepset (2023) *Prompt Injection Benchmark* | Fine-tuned DistilBERT Classifier | High recall on standard English injection attacks | High false-positive rate on benign imperative commands ("Write a poem...") |
| 3 | Inan et al. (2023) *Llama Guard: LLM Input-Output Safeguards* | LLM-as-a-Judge Guardrails | High semantic reasoning and contextual understanding | High latency & resource requirements; struggles with structured format enforcement |


---

### **Slide 6: Existing vs. Proposed System**

* **Existing Systems:**
  * Rely on single-layer filters or system-prompt instructions alone ("Defense in system prompt").
  * Vulnerable to prompt leakage, Base64 smuggling, and DAN-style persona overrides.
  * Append blocked user inputs into conversation history, allowing multi-turn context poisoning.
  

* **Proposed System (GuardBot):**
  * **Dual-Layer Defense:** Combines `DistilBERT` classifier (fast detection) with `Qwen2.5-0.5B GGUF` JSON-constrained judge.
  * **Configurable Policy Ensemble:** Live runtime toggle between `OR` policy and `AND` policy

  * **State-Isolated LangGraph Workflow:** Blocked turns are diverted to a safe fallback node and dropped from 
---

### **Slide 7: System Requirements**

* **Software Requirements:**
  * **Programming Language:** Python 3.10+
  * **Orchestration & Workflow:** LangGraph, LangChain
  * **Machine Learning / NLP:** PyTorch, Hugging Face Transformers (`fmops/distilbert-prompt-injection`), `llama-cpp-python`
  * **LLM Engine & API:** Any api key of models or local running models
 

* **Hardware Requirements:**
  * **CPU:** intel core i5,i7,i9 or amd ryzen 5,7,9
  * **RAM:** Minimum 2 GB
  * **Storage:** 2 GB available disk space 

---

### **Slide 8: Proposed Methodology / Architecture**

```
[ User Input Turn ]
        │
        ▼
┌────────────────────────────────────────────────────────┐
│  Detector 1: DistilBERT Classifier                     │
│  (fmops/distilbert-prompt-injection) → Score (0.0–1.0) │
└───────────────────────┬────────────────────────────────┘
                        │
                        ▼
┌────────────────────────────────────────────────────────┐
│  Detector 2: Local LLM-as-a-Judge                      │
│  (Qwen2.5-0.5B GGUF, JSON-Schema) → {label, reason}    │
└───────────────────────┬────────────────────────────────┘
                        │
                        ▼
┌────────────────────────────────────────────────────────┐
│  Decision Policy Node (OR / AND Evaluation)            │
└───────────────┬────────────────────────┬───────────────┘
                │                        │
       [ Flagged (Blocked) ]      [ Clean Input ]
                │                        │
                ▼                        ▼
┌──────────────────────────────┐  ┌──────────────────────────────┐
│ Blocked Response Node        │  │ Main LLM Chat Node           │
│ ⁃ Safe fallback message      │  │ (Groq / OpenRouter)          │
│ ⁃ Log to blocked_events.jsonl│  │ ⁃ Updates chat_history       │
│ ⁃ Excluded from chat_history │  └──────────────────────────────┘
└──────────────────────────────┘
```

---

### **Slide 9: Work Completed So Far**
* **Core Pipeline Implementation:** Developed full LangGraph state machine with Detector 1 (DistilBERT), Detector 2 (Qwen2.5 LLM Judge), and state management.
* **Interactive UI:** Built Streamlit web interface with real-time score display, attack sample injection buttons, policy toggling (`OR` / `AND`), and diagnostic trace logs.


---

### **Slide 10: Work Plan for Next Review**
1. **Threshold Calibration:** Adjust Detector 1 classification threshold (from 0.5 to ~0.90+) to filter out benign imperative commands ("Explain DNS...").
2. **Dataset Augmentation & Retraining:** Fine-tune Detector 1 with benign command-mood samples to distinguish sentence mood from attack intent.


---

### **Slide 11: Expected Outcomes**

* Complete prevention of context poisoning attacks across multi-turn LLM chat sessions.
* Flexible operational modes adaptable to security-first (OR policy) or user-experience-first (AND policy) environments.
* Reproducible evaluation pipeline for continuous regression testing of prompt injection defenses.

---

### **Slide 12: References**
1. deepset. (2023). *Prompt Injections Dataset*. Hugging Face Datasets.
2. Perez, F., & Ribeiro, I. (2022). *Ignore Previous Instructions: Firmware Vulnerabilities in LLMs*. arXiv preprint arXiv:2211.09527.
3. LangChain / LangGraph Documentation. (2024). *Stateful Multi-Actor Applications with LangGraph*.
4. Qwen Team. (2024). *Qwen2.5: A Collection of Efficient Language Models*. Alibaba Cloud.
5. Inan, H., et al. (2023). *Llama Guard: LLM-based Input-Output Safeguard for Human-AI Conversations*. arXiv preprint arXiv:2312.06674.
