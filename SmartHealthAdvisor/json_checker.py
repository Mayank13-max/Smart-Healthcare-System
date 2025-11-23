import json

def validate_json(file):
    try:
        with open(file) as f:
            json.load(f)
        print(file, "✔ Valid")
    except Exception as e:
        print(file, "❌ Error:", e)

validate_json("data/symptoms.json")
validate_json("data/diseases.json")
validate_json("data/health_tips.json")
