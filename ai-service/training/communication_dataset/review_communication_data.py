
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

records = []

with open(DATASET_PATH, "r", encoding="utf-8") as file:

    for line_number, line in enumerate(file, start=1):

        if not line.strip():
            continue

        record = json.loads(line)

        record["_line_number"] = line_number
        records.append(record)


print("\nCOMMUNICATION ANNOTATION REVIEW")
print("================================")
print("Total records:", len(records))


# Count ratings
rating_counts = {
    metric: Counter()
    for metric in metrics
}

for record in records:

    for metric in metrics:

        rating_counts[metric][record[metric]] += 1


# Display rating distribution
print("\nRATING DISTRIBUTION")
print("===================")

for metric in metrics:

    print(f"\n{metric.upper()}")

    for rating in range(1, 5):

        count = rating_counts[metric][rating]

        print(
            f"{rating} - {rating_labels[rating]}: {count}"
        )


# Identify possible annotation issues
print("\nPOTENTIAL ANNOTATION ISSUES")
print("===========================")

issue_count = 0


for record in records:

    text = record["text"]

    clarity = record["clarity"]
    organization = record["organization"]
    grammar = record["grammar"]
    conciseness = record["conciseness"]

    issues = []

    words = text.split()

    # Very short answers marked as excellent clarity
    if len(words) <= 4 and clarity == 4:

        issues.append(
            "Very short answer marked excellent clarity"
        )

    # Long answers marked excellent conciseness
    if len(words) >= 35 and conciseness == 4:

        issues.append(
            "Long answer marked excellent conciseness"
        )

    # Very short fragmented answers marked excellent organization
    if len(words) <= 6 and organization == 4:

        issues.append(
            "Very short answer marked excellent organization"
        )

    # Repeated words may indicate unnecessary repetition
    normalized_words = [
        word.lower().strip(".,!?;:")
        for word in words
    ]

    if len(normalized_words) >= 8:

        repeated_count = (
            len(normalized_words) -
            len(set(normalized_words))
        )

        if repeated_count >= 4 and conciseness >= 3:

            issues.append(
                "Repeated words but conciseness rated highly"
            )

    # Display possible issues
    if issues:

        issue_count += 1

        print("\n-----------------------------------")
        print("Line:", record["_line_number"])
        print("Answer:", text)

        print(
            "Ratings:",
            f"Clarity={clarity},",
            f"Organization={organization},",
            f"Grammar={grammar},",
            f"Conciseness={conciseness}"
        )

        for issue in issues:

            print("Possible issue:", issue)


print("\n===================================")
print("Potentially questionable records:", issue_count)
print("ANNOTATION REVIEW COMPLETED!")
