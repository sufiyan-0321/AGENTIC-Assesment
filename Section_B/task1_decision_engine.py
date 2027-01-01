"""
M20-A1 | Section B | Task 1
AI Technique Decision Engine

Recommends Prompt Engineering, RAG, or Fine-Tuning for a
food-delivery use case using a rule-based decision tree.
"""


def recommend_technique(
    update_frequency: str,
    data_in_external_docs: str,
    needs_custom_behaviour: str,
    latency_budget: str
) -> dict:
    """Select an AI technique based on four use-case criteria."""
    update_frequency = update_frequency.strip().lower()
    data_in_external_docs = data_in_external_docs.strip().lower()
    needs_custom_behaviour = needs_custom_behaviour.strip().lower()
    latency_budget = latency_budget.strip().lower()

    valid_values = {
        "update_frequency": (update_frequency, {"high", "low"}),
        "data_in_external_docs": (data_in_external_docs, {"yes", "no"}),
        "needs_custom_behaviour": (needs_custom_behaviour, {"yes", "no"}),
        "latency_budget": (latency_budget, {"low", "high"}),
    }

    for field, (value, allowed) in valid_values.items():
        if value not in allowed:
            raise ValueError(
                f"Invalid {field}: {value!r}. Expected one of {sorted(allowed)}."
            )

    # Rule 1: Frequently changing external information is best handled by RAG.
    if data_in_external_docs == "yes" and update_frequency == "high":
        return {
            "technique": "RAG",
            "justification": (
                "RAG retrieves current information from external documents, "
                "so frequently changing menu or policy data can be updated without retraining. "
                "It grounds the response in retrieved content and is more suitable than "
                "storing volatile facts in model weights."
            )
        }

    # Rule 2: External documents with low update frequency can still use RAG.
    if data_in_external_docs == "yes" and update_frequency == "low":
        return {
            "technique": "RAG",
            "justification": (
                "RAG can retrieve relevant facts from the available external documents "
                "instead of relying only on information learned during training. "
                "It is useful when answers must remain traceable to the source material."
            )
        }

    # Rule 3: Custom behaviour with a high latency budget can use fine-tuning.
    if needs_custom_behaviour == "yes" and latency_budget == "high":
        return {
            "technique": "Fine-Tuning",
            "justification": (
                "Fine-tuning can adapt the model to specialised food-delivery language, "
                "classification patterns, and consistent response behaviour. "
                "It is suitable when enough representative training examples are available."
            )
        }

    # Rule 4: Custom behaviour with a tight latency budget favours prompting.
    if needs_custom_behaviour == "yes" and latency_budget == "low":
        return {
            "technique": "Prompt Engineering",
            "justification": (
                "Prompt engineering can guide the model with explicit instructions "
                "and examples without requiring a model-training step. "
                "It is a practical starting point when the required behaviour can be "
                "described clearly in the prompt."
            )
        }

    # Rule 5: No external documents and no special behaviour: use prompting.
    if data_in_external_docs == "no" and needs_custom_behaviour == "no":
        return {
            "technique": "Prompt Engineering",
            "justification": (
                "Prompt engineering is sufficient for a straightforward task that "
                "does not depend on external knowledge or specialised model behaviour. "
                "It avoids the extra retrieval or training pipeline."
            )
        }

    # Rule 6: Fallback for remaining combinations.
    return {
        "technique": "Prompt Engineering",
        "justification": (
            "A clear prompt is the simplest baseline for this combination of inputs. "
            "The solution can be reassessed for RAG or fine-tuning if external knowledge "
            "or specialised behaviour becomes necessary."
        )
    }


def main():
    """Run the decision engine against four food-delivery scenarios."""
    scenarios = [
        ("Real-time menu recommendations", ("high", "yes", "no", "low")),
        ("Complaint categorisation", ("low", "no", "yes", "high")),
        ("Order confirmation message generation", ("low", "no", "no", "low")),
        ("Domain-specific restaurant FAQ answering", ("low", "yes", "no", "high")),
    ]

    print("=" * 72)
    print("M20-A1 | TASK 1: AI TECHNIQUE DECISION ENGINE")
    print("=" * 72)

    for number, (name, inputs) in enumerate(scenarios, start=1):
        result = recommend_technique(*inputs)
        print(f"\nScenario {number}: {name}")
        print(f"Inputs: {inputs}")
        print(f"Recommended technique: {result['technique']}")
        print(f"Justification: {result['justification']}")

    print("\n" + "=" * 72)
    print("All scenarios processed successfully.")
    print("=" * 72)


if __name__ == "__main__":
    main()
