from rules import apply_rules

def diagnose(symptom_set):
    results = apply_rules(symptom_set)

    sorted_results = sorted(
        results.items(),
        key=lambda x: x[1]["score"],
        reverse=True
    )

    return sorted_results[:3]  # Return Top 3 diseases
