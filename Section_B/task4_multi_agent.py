"""M20-A1 Section B Task 4: Multi-Agent Order Lifecycle."""

from time import perf_counter


class OrderAgent:
    def process(self, data):
        required = ("customer", "restaurant", "item", "quantity")
        missing = [key for key in required if key not in data]
        if missing:
            raise ValueError(f"Missing order fields: {missing}")
        return {"customer": data["customer"], "restaurant": data["restaurant"],
                "item": data["item"], "quantity": int(data["quantity"]),
                "order_id": data.get("order_id", "FD4521"), "status": "accepted"}


class DispatchAgent:
    PARTNERS = [
        {"name": "Aarav", "eta": 28, "available": True},
        {"name": "Diya", "eta": 35, "available": True},
        {"name": "Kabir", "eta": 24, "available": False},
    ]

    def process(self, data):
        available = [p for p in self.PARTNERS if p["available"]]
        if not available:
            return {"status": "unassigned", "partner": None, "eta_minutes": None}
        partner = min(available, key=lambda p: p["eta"])
        return {"status": "assigned", "partner": partner["name"], "eta_minutes": partner["eta"]}


class SupportAgent:
    def process(self, data):
        feedback = data["feedback"].lower()
        if any(k in feedback for k in ("fraud", "unsafe", "injury", "threat")):
            classification, technique = "escalate", "fine_tuned"
        elif any(k in feedback for k in ("late", "cold", "wrong", "missing", "bad", "rude")):
            classification, technique = "complaint", "rag"
        else:
            classification, technique = "positive", "prompt"
        return {"classification": classification, "technique_selected": technique,
                "feedback": data["feedback"]}


class Coordinator:
    def __init__(self):
        self.order_agent, self.dispatch_agent, self.support_agent = OrderAgent(), DispatchAgent(), SupportAgent()

    def run_lifecycle(self, customer_input, feedback):
        started = perf_counter()
        order = self.order_agent.process(customer_input)
        dispatch = self.dispatch_agent.process(order)
        support = self.support_agent.process({"order": order, "dispatch": dispatch, "feedback": feedback})
        report = {"order_summary": order, "dispatch_details": dispatch,
                  "feedback_classification": support["classification"],
                  "technique_selected": support["technique_selected"],
                  "simulated_processing_time_seconds": round(perf_counter() - started, 6)}
        print("\n" + "=" * 60 + "\nORDER LIFECYCLE REPORT")
        for key, value in report.items():
            print(f"{key}: {value}")
        return report


def main():
    coordinator = Coordinator()
    scenarios = [
        ({"customer": "Aisha", "restaurant": "Saravana Bhavan", "item": "Masala Dosa", "quantity": 2, "order_id": "FD4521"}, "Delivered on time, delicious food."),
        ({"customer": "Rahul", "restaurant": "Pizza Corner", "item": "Pizza", "quantity": 1, "order_id": "FD4522"}, "Order was late and cold."),
    ]
    for order, feedback in scenarios:
        coordinator.run_lifecycle(order, feedback)


if __name__ == "__main__":
    main()
