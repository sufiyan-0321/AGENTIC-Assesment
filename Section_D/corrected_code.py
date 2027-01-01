"""M20-A1 Section D: Corrected ReAct support agent.
Tools are simulated and do not issue actual refunds.
"""
import re


def lookup_order_status(order_id):
    orders = {"FD4521": {"status": "delivered", "minutes_late": 40, "reported_condition": "cold"}}
    record = orders.get(order_id.upper())
    return {"ok": True, "data": record} if record else {"ok": False, "error": "order not found"}


def check_refund_eligibility(order_id):
    if order_id.upper() == "FD4521":
        return {"ok": True, "data": {"eligible_for_review": True, "reason": "verified 40-minute delay"}}
    return {"ok": False, "error": "order not found"}


def react_agent(query):
    match = re.search(r"\bFD\d+\b", query, re.I)
    if not match:
        return "Please provide an order ID such as FD4521."
    order_id = match.group().upper()
    print("Cycle 1 Thought: Verify the order before considering compensation.")
    print(f"Cycle 1 Action: lookup_order_status({order_id!r})")
    try:
        first = lookup_order_status(order_id)
    except Exception as error:
        first = {"ok": False, "error": f"tool failure: {type(error).__name__}"}
    print(f"Cycle 1 Observation: {first}")

    print("Cycle 2 Thought: Use the first observation; only check eligibility for a verified order.")
    if first.get("ok"):
        print(f"Cycle 2 Action: check_refund_eligibility({order_id!r})")
        try:
            second = check_refund_eligibility(order_id)
        except Exception as error:
            second = {"ok": False, "error": f"tool failure: {type(error).__name__}"}
    else:
        print("Cycle 2 Action: refund lookup skipped because order verification failed.")
        second = {"ok": False, "error": "skipped after failed order lookup"}
    print(f"Cycle 2 Observation: {second}")

    if not first.get("ok"):
        final = "I could not verify the order. Please check the ID or contact support."
    elif not second.get("ok"):
        final = "Order found, but refund eligibility could not be verified; I will route this for review."
    else:
        final = "The order supports a compensation review. A full refund is not promised until policy review is complete."
    print(f"Final response: {final}")
    return final


if __name__ == "__main__":
    react_agent("My order #FD4521 was 40 minutes late and the food arrived cold.")
    print("\n--- Not-found test ---")
    react_agent("Please check order #FD9999.")
    print("\n--- Missing-ID test ---")
    react_agent("My food arrived cold.")
