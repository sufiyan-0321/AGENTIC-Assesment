# M20-A1 — Agentic Food Delivery Assessment

Python 3 solutions for Sections A–D of the Data Science M20-A1 assessment.

## Contents
- `Section_A/theoretical_answers.md` — six concept-application answers.
- `Section_B/task1_decision_engine.py` — rule-based technique selection.
- `Section_B/task2_delivery_agent.py` — keyword-routed tool-calling class and MCP-style schemas.
- `Section_B/task3_memory_strategy.py` — per-user memory and strategy selection.
- `Section_B/task4_multi_agent.py` — Order → Dispatch → Support orchestration.
- `Section_C/food_delivery_assistant.py` — interactive menu-driven capstone.
- `Section_D/` — exact prompt, initial AI draft, corrected ReAct example and correction-note template.

## Requirements and run commands
Python 3.10+; standard library only. All tools are deterministic simulations; they do not connect to real restaurants, payment systems or delivery providers.

```bash
python Section_B/task1_decision_engine.py
python Section_B/task2_delivery_agent.py
python Section_B/task3_memory_strategy.py
python Section_B/task4_multi_agent.py
python Section_C/food_delivery_assistant.py
python Section_D/ai_original_code.py
python Section_D/corrected_code.py
```

The Section C capstone is interactive: choose 1–4 to run a tool and 0 to print the session report. Capture terminal screenshots after running the programs and add them to a `screenshots/` directory before submission.

## AI-use disclosure
AI assistance was used to draft and organise parts of this assessment. Section D includes the prompt, initial draft and corrected example. The assessment specifically requires independent manual testing without AI. Run the code yourself, identify and fix at least one issue independently, and rewrite the correction note to accurately describe what you personally tested and changed. Do not submit a claim of manual testing unless you performed it.
