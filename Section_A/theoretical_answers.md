# Section A — Concept Application

## Q1. Prompt engineering, RAG and fine-tuning
Prompt engineering provides instructions, examples and output constraints. It is useful for eliciting dietary preferences and asking clarifying questions, but it does not supply dependable access to changing menu availability or a user's complete order history. RAG retrieves current menu items, ingredients, allergens, prices and availability from maintained sources, and can retrieve authorised user preferences. Daily menu changes can be reflected through the ingestion/indexing pipeline without retraining. Fine-tuning can improve food-domain intent recognition and consistent response style when representative labelled data exists, but model weights are a poor store for volatile menu facts or private per-user history. I recommend prompt engineering plus RAG as the core solution, with fine-tuning only if evaluation demonstrates a need for specialised behaviour. Enforce allergy restrictions in application logic, verify availability before presenting a dish, and ask about ambiguity. Prompt-only lacks grounded freshness; fine-tuning alone is costly to keep current.

## Q2. LoRA on an 8 GB GPU
Full fine-tuning updates the original model weights and typically stores gradients and optimiser states for many parameters, making memory use high. LoRA freezes the pre-trained weights and learns small low-rank matrices A and B that approximate a weight update, ΔW = B·A. Only adapter parameters require gradients and optimiser states, substantially reducing training memory and adapter checkpoint size. Quantisation, gradient checkpointing and small batches can reduce memory further, but an 8 GB GPU does not guarantee every 7B configuration will fit. The trade-off is constrained adaptation capacity: low-rank adapters may not match full fine-tuning on every task, and rank/target modules must be validated.

## Q3. Fine-tuning limitations
**Limitation 1: limited coverage/generalisation.** A classifier trained on 6,000 tickets can learn common cases but miss rare complaints absent from its training distribution. Re-fine-tuning is appropriate when enough representative, accurately labelled examples can be collected and evaluated across affected groups. Few-shot prompting can be a short-term aid when a small number of reviewed examples clarify a rare pattern, but it is not a substitute for validation.

**Limitation 2: model weights are not a live, auditable knowledge source.** The model may not know current escalation policies or facts about a specific case. RAG is appropriate when trusted, maintained policy documents or case records exist and can be retrieved. If no reliable evidence exists, escalate to a human and collect examples before retraining; retrieval cannot solve missing source information.

## Q4. Perceive–Think–Act
**Perceive:** extract Saravana Bhavan, two Masala Dosas, delivery requested for 7 PM tonight. Resolve the user's timezone, date, delivery address and whether 7 PM means arrival time; ask if any detail is ambiguous or missing.

**Think:** validate item, quantity, restaurant service area, operating hours and available slots. Do not assume the address or silently substitute an item.

**Act, in order:** retrieve authenticated customer address; check restaurant availability for the requested time/address; retrieve menu item and price; estimate ETA/available slots; present item, total, address and timing for explicit confirmation; only then place the order. If unavailable at 7 PM, use the observation to check valid alternative slots or restaurants, present choices and ask the customer. Repeat availability checks after the user chooses; never place a substitute order without confirmation.

## Q5. Database MCP server
Expose allow-listed tools: list_tables, describe_table, run_select_query and a purpose-built get_order_summary(order_id). Grant read-only access because analysts and support staff need operational visibility, not authority to mutate payments or orders. Example question: “Why is order FD4521 delayed, and what is its latest ETA?” Query an approved delivery view for status and ETA. Safeguards include least-privilege database credentials, views excluding phone/payment columns, column-level permissions, parameterised queries, SELECT-only SQL validation, table/column allow-lists, masking, row limits, timeouts and audit logs. Do not rely on the LLM prompt alone to prevent sensitive-data disclosure.

## Q6. ReAct for a late, cold order
**Cycle 1 — Reason:** verify FD4521 and delivery timestamps before promising compensation. **Action:** lookup_order_status(FD4521) and get_delivery_timeline(FD4521). **Observation:** suppose the tools confirm delivery 40 minutes after ETA and completed status; timestamps cannot independently prove food temperature.

**Cycle 2 — Reason:** check policy and prior adjustments before offering a financial remedy. **Action:** check_compensation_policy(FD4521, late_delivery/cold_food) and get_prior_adjustments(FD4521). **Observation:** suppose policy permits a capped credit for verified delay and requires human review for a full refund; no prior adjustment exists.

**Cycle 3 — Reason:** offer only authorised compensation and route the full-refund request for review. **Action:** create_support_case(...), and apply a permitted credit only after required authorisation and customer acceptance. **Observation:** communicate the case ID and confirmed credit status. Separating reasoning from action prevents an unverified claim from triggering a financial change; tool observations, policy checks and authorisation constrain the agent's actions.
