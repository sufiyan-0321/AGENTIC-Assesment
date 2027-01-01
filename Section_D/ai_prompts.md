# Section D — Exact AI prompt

Build a self-contained Python 3 console program for a food-delivery customer-support agent using a simplified ReAct (Reason + Action + Observation) loop. It must execute at least two complete cycles and print each cycle's thought, action call and observation. Include callable tools lookup_order_status(order_id) and check_refund_eligibility(order_id). Handle tool errors and "not found" results without crashing, and incorporate observations into the next reasoning step. Keep the example deterministic and clearly labelled for M20-A1 Section D.

The initial draft is in `ai_original_code.py`. The corrected version and explanation are in `corrected_code.py` and `improvement_note.md`.
