"""M20-A1 Section C: Interactive Agentic Food Delivery Assistant.
All tools are deterministic simulations; no real orders or payments are made.
"""
from pprint import pprint


def place_order(restaurant, item, quantity):
    if quantity < 1:
        return "Order rejected: quantity must be positive."
    return f"Simulated order FD{1000 + quantity}: {quantity} x {item} from {restaurant}."


def track_order(order_id):
    return f"Order {order_id.upper()}: out for delivery; simulated ETA 25 minutes."


def file_complaint(order_id, issue):
    return f"Complaint recorded for {order_id.upper()}: {issue}."


def get_recommendations(cuisine, memory):
    selected = cuisine.strip() or memory.get("preferred_cuisine") or "Indian"
    return f"{selected} recommendations: Masala Dosa, Paneer Tikka, Veg Biryani."


TOOL_SCHEMAS = [
    {"name": "place_order", "description": "Place a simulated restaurant order", "parameters": {"restaurant": "string", "item": "string", "quantity": "integer"}},
    {"name": "track_order", "description": "Track an existing simulated order", "parameters": {"order_id": "string"}},
    {"name": "file_complaint", "description": "Record an order complaint", "parameters": {"order_id": "string", "issue": "string"}},
    {"name": "get_recommendations", "description": "Recommend dishes using cuisine preference", "parameters": {"cuisine": "string"}},
]


def decide_response_strategy(action_type, memory):
    if action_type == "file_complaint" and memory["complaints_filed"]:
        return "fine_tuned"
    if action_type in {"track_order", "get_recommendations"} or memory["orders_placed"]:
        return "rag"
    return "prompt"


class FoodDeliveryAssistant:
    def __init__(self):
        self.session_log = []
        self.session_memory = {
            "orders_placed": [], "complaints_filed": [],
            "preferred_cuisine": None, "interaction_count": 0,
        }

    def record(self, action, tool, arguments, result):
        strategy = decide_response_strategy(action, self.session_memory)
        self.session_memory["interaction_count"] += 1
        self.session_log.append({
            "action": action, "tool": tool, "arguments": arguments,
            "result": result, "strategy": strategy,
        })
        print(f"Tool result: {result}\nStrategy: {strategy}")

    def run_action(self, choice):
        if choice == "1":
            restaurant = input("Restaurant: ").strip()
            item = input("Item: ").strip()
            quantity = int(input("Quantity: "))
            args = {"restaurant": restaurant, "item": item, "quantity": quantity}
            result = place_order(**args)
            if result.startswith("Simulated order"):
                self.session_memory["orders_placed"].append(result.split()[2].rstrip(":"))
            self.record("place_order", "place_order", args, result)
        elif choice == "2":
            args = {"order_id": input("Order ID: ").strip()}
            self.record("track_order", "track_order", args, track_order(**args))
        elif choice == "3":
            args = {"order_id": input("Order ID: ").strip(), "issue": input("Issue: ").strip()}
            result = file_complaint(**args)
            self.session_memory["complaints_filed"].append(args.copy())
            self.record("file_complaint", "file_complaint", args, result)
        elif choice == "4":
            args = {"cuisine": input("Cuisine (blank uses memory): ").strip()}
            result = get_recommendations(args["cuisine"], self.session_memory)
            if args["cuisine"]:
                self.session_memory["preferred_cuisine"] = args["cuisine"]
            self.record("get_recommendations", "get_recommendations", args, result)
        else:
            print("Choose 1, 2, 3, 4 or 0.")

    def print_report(self):
        print("\n=== SESSION REPORT ===")
        for number, entry in enumerate(self.session_log, 1):
            print(f"{number}. {entry['action']} | tool={entry['tool']} | strategy={entry['strategy']}")
            print(f"   args={entry['arguments']} | result={entry['result']}")
        print("Final memory:")
        pprint(self.session_memory)


def main():
    agent = FoodDeliveryAssistant()
    print("M20-A1 | SECTION C — TOOL SCHEMAS")
    pprint(TOOL_SCHEMAS)
    while True:
        print("\n1. Place Order\n2. Track Order\n3. File Complaint\n4. Get Personalised Recommendations\n0. Exit")
        choice = input("Select: ").strip()
        if choice == "0":
            agent.print_report()
            break
        try:
            agent.run_action(choice)
        except (ValueError, TypeError) as error:
            print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
