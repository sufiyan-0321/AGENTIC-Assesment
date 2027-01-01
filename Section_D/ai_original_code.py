"""M20-A1 Section D: AI-assisted first draft, before correction."""

def lookup_order_status(order_id):
    return {"FD4521": "delivered"}.get(order_id, "not found")


def check_refund_eligibility(order_id):
    return "eligible" if order_id == "FD4521" else "not found"


def react_agent(query):
    order_id = query.split("#")[-1].split()[0]
    for number, tool in enumerate((lookup_order_status, check_refund_eligibility), 1):
        print(f"Cycle {number} Thought: I should check {tool.__name__}.")
        print(f"Cycle {number} Action: {tool.__name__}({order_id!r})")
        observation = tool(order_id)
        print(f"Cycle {number} Observation: {observation}")
    print("Final response: I checked the order and refund eligibility.")


if __name__ == "__main__":
    react_agent("My order #FD4521 was late and cold; I want a refund.")
