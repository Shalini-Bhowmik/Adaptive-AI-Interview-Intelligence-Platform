
import json
from pathlib import Path

DATASET_PATH = Path(__file__).parent / "communication_data.jsonl"

records = []

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if line.strip():
            record = json.loads(line)
            record["_line"] = line_number
            records.append(record)

labels = {
    1: "Poor",
    2: "Needs Improvement",
    3: "Good",
    4: "Excellent"
}

print("\nCLARITY LABEL AUDIT")
print("===================")

for rating in range(1, 5):

    group = [
        record for record in records
        if record["clarity"] == rating
    ]

    print(f"\n\nRATING {rating} - {labels[rating]}")
    print("-" * 45)

    # Display up to 10 evenly distributed examples
    if len(group) <= 10:
        selected = group
    else:
        indexes = [
            round(i * (len(group) - 1) / 9)
            for i in range(10)
        ]
        selected = [group[i] for i in indexes]

    for record in selected:
        print(f"\nLine: {record['_line']}")
        print("Answer:", record["text"])
        print("Clarity:", record["clarity"])

print("\n\nCLARITY AUDIT SAMPLE COMPLETED!")
