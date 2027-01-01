"""M20-A1 Section B Task 3: Memory-Aware Strategy Selector."""

def prompt_template_response(query):
    return f"Thanks for contacting food delivery support. I can help with: {query}"


def rag_lookup_response(query):
    return f"[Simulated RAG] Retrieved relevant menu/catalogue context for: {query}. Verify live availability before ordering."


def fine_tuned_response(query):
    return f"[Simulated fine-tuned support] I understand the complaint: {query}. I will guide the next support step."


class MemoryAwareAgent:
    def __init__(self):
        self.memory = {}

    def decide_strategy(self, user_id, query):
        memory = self.memory.setdefault(user_id, {
            "interaction_count": 0, "preferred_cuisine": None, "last_complaint": None
        })
        q = query.lower()
        complaint = any(k in q for k in ("complaint", "wrong", "cold", "late", "rude", "missing"))
        menu = any(k in q for k in ("menu", "dish", "food", "pizza", "dosa", "biryani", "recommend"))
        if complaint and memory["interaction_count"] >= 3:
            strategy, response = "fine_tuned", fine_tuned_response(query)
            memory["last_complaint"] = query
        elif menu:
            strategy, response = "rag_lookup", rag_lookup_response(query)
            for cuisine in ("south indian", "italian", "mexican", "indian", "chinese"):
                if cuisine in q:
                    memory["preferred_cuisine"] = cuisine
                    break
        else:
            strategy, response = "prompt_template", prompt_template_response(query)
        memory["interaction_count"] += 1
        return strategy, response


def main():
    agent = MemoryAwareAgent()
    queries = [
        "Hello, I need account help",
        "Show South Indian dosa dishes",
        "Recommend a biryani dish",
        "My previous order arrived cold; I want to complain",
        "The delivery was late and an item was missing",
    ]
    for index, query in enumerate(queries, 1):
        strategy, response = agent.decide_strategy("user_001", query)
        print(f"\nInteraction {index}: {query}\nStrategy: {strategy}\nResponse: {response}")
        print(f"Memory: {agent.memory['user_001']}")


if __name__ == "__main__":
    main()
