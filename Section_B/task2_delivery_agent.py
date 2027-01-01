"""M20-A1 Section B Task 2: Tool-Calling Delivery Agent."""

def check_restaurant_status(name):
    states = {"saravana bhavan": "open", "pizza corner": "busy", "taco town": "closed"}
    return f"Restaurant {name}: {states.get(name.lower(), 'status unknown')}."


def get_estimated_delivery_time(order_id):
    eta = {"FD4521": 35, "FD1001": 25, "FD2002": 50}.get(order_id.upper())
    return f"ETA for {order_id.upper()}: {eta} minutes." if eta else f"Order {order_id} not found."


def apply_discount(order_id, reason):
    return f"Simulated 10% discount for {order_id.upper()}: {reason}" if order_id and reason else "Order ID and reason required."


def file_complaint(order_id, issue):
    return f"Complaint registered for {order_id.upper()}: {issue}" if order_id and issue else "Order ID and issue required."


TOOL_SCHEMAS = [
    {"name": "check_restaurant_status", "description": "Check restaurant availability", "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}},
    {"name": "get_estimated_delivery_time", "description": "Get order ETA", "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}},
    {"name": "apply_discount", "description": "Simulate a service recovery discount", "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}, "reason": {"type": "string"}}, "required": ["order_id", "reason"]}},
    {"name": "file_complaint", "description": "Register a complaint", "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}, "issue": {"type": "string"}}, "required": ["order_id", "issue"]}},
]


class FoodDeliveryAgent:
    def __init__(self):
        self.log = []
        self.tools = {
            "check_restaurant_status": check_restaurant_status,
            "get_estimated_delivery_time": get_estimated_delivery_time,
            "apply_discount": apply_discount,
            "file_complaint": file_complaint,
        }

    def think(self, query):
        import re
        q = query.lower()
        match = re.search(r"\bFD\d+\b", query, re.I)
        order_id = match.group().upper() if match else ""
        if any(k in q for k in ("complaint", "complain", "cold", "wrong", "rude")):
            tool, args = "file_complaint", {"order_id": order_id, "issue": query}
        elif any(k in q for k in ("discount", "refund", "coupon")):
            tool, args = "apply_discount", {"order_id": order_id, "reason": query}
        elif any(k in q for k in ("track", "eta", "late", "delivery time")):
            tool, args = "get_estimated_delivery_time", {"order_id": order_id}
        elif any(k in q for k in ("restaurant", "open", "closed", "status")):
            name = query.split(":", 1)[-1].strip() if ":" in query else "Saravana Bhavan"
            tool, args = "check_restaurant_status", {"name": name}
        else:
            tool, args = "no_tool", {}
        if tool == "no_tool":
            result = "Please specify restaurant status, tracking, discount or complaint."
        elif "order_id" in args and not order_id:
            result = f"Cannot call {tool}: include an order ID such as FD4521."
        else:
            result = self.tools[tool](**args)
        self.log.append((query, tool, result))
        return result


def main():
    print("M20-A1 | SECTION B | TASK 2 — TOOL SCHEMAS")
    for schema in TOOL_SCHEMAS:
        print(schema)
    agent = FoodDeliveryAgent()
    tests = [
        "Is restaurant: Saravana Bhavan open?",
        "Track order FD4521 and give ETA",
        "Apply a discount to FD1001",
        "File complaint for cold food on FD2002",
        "My order FD4521 is late",
    ]
    for query in tests:
        print(f"\nCustomer: {query}\nAgent: {agent.think(query)}")
    print("\nSession log:")
    for row in agent.log:
        print(row)


if __name__ == "__main__":
    main()
