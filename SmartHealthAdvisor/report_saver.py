import json
import datetime

def save_report(symptoms, results):
    entry = {
        "time": str(datetime.datetime.now()),
        "symptoms": symptoms,
        "diagnosis": [
            {
                "disease": disease,
                "score": data["score"],
                "matched": data["matched"]
            }
            for disease, data in results
        ]
    }

    with open("data/saved_reports.json", "a") as f:
        f.write(json.dumps(entry) + "\n")
