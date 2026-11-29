
import json
from pathlib import Path
from collections import Counter

DATASET_PATH = Path(__file__).parent / "communication_data.jsonl"

metrics = [
    "clarity",
    "organization",
    "grammar",
    "conciseness"
]

rating_labels = {
    1: "Poor",
    2: "Needs Improvement",
    3: "Good",
    4: "Excellent"
}

rating_counts = {
    metric: Counter()
    for metric in metrics
}

with open(DATASET_PATH, "r", encoding="utf-8") as file:

    records = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

total = len(records)

print("\nCOMMUNICATION DATASET ANALYSIS")
print("================================")
print("Total examples:", total)

for metric in metrics:

    print(f"\n{metric.upper()}")
    print("-" * 35)

    for record in records:
        rating_counts[metric][record[metric]] += 1

    for rating in range(1, 5):

        count = rating_counts[metric][rating]
        percentage = (count / total) * 100 if total else 0

        print(
            f"{rating} - {rating_labels[rating]}: "
            f"{count} examples ({percentage:.2f}%)"
        )

print("\nANALYSIS COMPLETED!")
