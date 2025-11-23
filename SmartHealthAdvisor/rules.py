import json

def load_data():
    with open("data/diseases.json") as f:
        diseases = json.load(f)
    with open("data/health_tips.json") as f:
        tips = json.load(f)
    return diseases, tips


def rule_match(required_symptoms, user_symptoms):
    """
    Matches required symptoms of a disease against user symptoms.
    Returns confidence score and matched symptoms.
    """
    matched = set(required_symptoms).intersection(user_symptoms)
    score = len(matched) / len(required_symptoms)
    return score, list(matched)


def apply_rules(user_symptoms):
    diseases, tips = load_data()
    results = {}

    for disease, req_symptoms in diseases.items():
        score, matched = rule_match(req_symptoms, user_symptoms)
        results[disease] = {
            "score": score,
            "matched": matched,
            "advice": tips.get(disease, "No advice available.")
        }

    return results
