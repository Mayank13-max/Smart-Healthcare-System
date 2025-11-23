import json
from inference import diagnose

with open("data/sample_inputs.json") as f:
    tests = json.load(f)

def run_tests():
    for i, case in enumerate(tests, start=1):
        print(f"\nTEST {i}")
        result = diagnose(set(case["symptoms"]))
        for disease, data in result:
            print(f"{disease}: {data['score']*100:.1f}%")

if __name__ == "__main__":
    run_tests()
