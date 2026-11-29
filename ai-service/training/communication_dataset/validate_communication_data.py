
import json
from pathlib import Path

DATASET_PATH = Path(__file__).parent / "communication_data.jsonl"

required_fields = {
    "text",
    "clarity",
    "organization",
    "grammar",
    "conciseness"
}

rating_fields = [
    "clarity",
    "organization",
    "grammar",
    "conciseness"
]

errors = []
seen_texts = {}
total_records = 0

with open(DATASET_PATH, "r", encoding="utf-8") as file:

    for line_number, line in enumerate(file, start=1):

        if not line.strip():
            continue

        try:
            record = json.loads(line)

        except json.JSONDecodeError:
            errors.append(
                f"Line {line_number}: Invalid JSON"
            )
            continue

        total_records += 1

        # Check required fields
        missing = required_fields - record.keys()

        if missing:
            errors.append(
                f"Line {line_number}: Missing fields {missing}"
            )
            continue

        # Check answer text
        if not isinstance(record["text"], str) or not record["text"].strip():

            errors.append(
                f"Line {line_number}: Invalid or empty answer text"
            )

        else:

            normalized_text = record["text"].strip().lower()

            # Check duplicate answers and report original line
            if normalized_text in seen_texts:

                errors.append(
                    f"Line {line_number}: Duplicate answer "
                    f"(first appeared on line {seen_texts[normalized_text]})"
                )

            else:
                seen_texts[normalized_text] = line_number

        # Check rating values
        for field in rating_fields:

            rating = record[field]

            if type(rating) is not int or not 1 <= rating <= 4:

                errors.append(
                    f"Line {line_number}: Invalid {field} rating: {rating}"
                )


print("\nCOMMUNICATION DATASET VALIDATION")
print("================================")
print("Total records:", total_records)
print("Unique answers:", len(seen_texts))
print("Errors found:", len(errors))

if errors:

    print("\nVALIDATION ERRORS:")

    for error in errors:
        print(error)

else:

    print("\nDataset structure is valid!")
