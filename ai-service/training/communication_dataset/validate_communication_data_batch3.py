import json
from pathlib import Path

FILE_PATH = Path(__file__).parent / "additional_communication_data_batch3.jsonl"

def validate_dataset():

    errors = []
    records = []

    with FILE_PATH.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                errors.append(f"Line {line_number}: Invalid JSON")
                continue

            required_fields = [
                "text",
                "clarity",
                "organization",
                "grammar",
                "conciseness"
            ]

            for field in required_fields:
                if field not in record:
                    errors.append(
                        f"Line {line_number}: Missing field '{field}'"
                    )

            if not all(field in record for field in required_fields):
                continue

            if not isinstance(record["text"], str) or not record["text"].strip():
                errors.append(f"Line {line_number}: Invalid text")

            for field in ["clarity", "organization", "grammar", "conciseness"]:
                value = record[field]

                if type(value) is not int or value not in [1, 2, 3, 4]:
                    errors.append(
                        f"Line {line_number}: Invalid {field} rating"
                    )

            records.append(record)

    answers = [record["text"].strip().lower() for record in records]

    if len(answers) != len(set(answers)):
        errors.append("Duplicate answers found inside Batch 3")

    print("\nBATCH 3 VALIDATION")
    print("===================")
    print("Total records:", len(records))
    print("Unique answers:", len(set(answers)))
    print("Errors found:", len(errors))

    if errors:
        for error in errors:
            print(error)
    else:
        print("\nBatch 3 structure is valid!")

    print("\nCLARITY DISTRIBUTION")

    for rating in range(1, 5):
        count = sum(
            record["clarity"] == rating
            for record in records
        )
        print(f"Rating {rating}: {count}")


if __name__ == "__main__":
    validate_dataset()