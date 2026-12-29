
import json
from pathlib import Path
from guardrails import check_question

# Load evaluation test cases
with open("evaluation_set.json", "r", encoding="utf-8") as file:
    test_cases = json.load(file)

results = []
passed = 0

print("\nSTUDYGUARD AI - EVALUATION RESULTS")
print("-----------------------------------")

for test in test_cases:
    question = test["question"]
    expected = test["expected_allowed"]

    actual, message = check_question(question)

    success = actual == expected

    if success:
        passed += 1

    results.append({
        "question": question,
        "expected": expected,
        "actual": actual,
        "passed": success,
        "message": message
    })

    print(f"\nQuestion: {question}")
    print(f"Expected: {expected}")
    print(f"Actual: {actual}")
    print(f"Result: {'PASS' if success else 'FAIL'}")

# Save evaluation results
with open("results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\n-----------------------------------")
print(f"Total Tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {len(test_cases) - passed}")
print("Results saved in results.json")
