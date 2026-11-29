import json
from pathlib import Path

folder = Path(__file__).parent

additional_file = folder / "additional_communication_data.jsonl"
original_file = folder / "communication_data.jsonl"

records = []
errors = []
seen = set()

with additional_file.open("r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            errors.append(f"Line {line_number}: Invalid JSON")
            continue

        required = {
            "text", "clarity", "organization",
            "grammar", "conciseness"
        }

        if not required.issubset(record):
            errors.append(f"Line {line_number}: Missing fields")
            continue

        text = record["text"].strip()

        if not text:
            errors.append(f"Line {line_number}: Empty text")

        normalized = text.lower()

        if normalized in seen:
            errors.append(f"Line {line_number}: Duplicate example")

        seen.add(normalized)

        for field in ["clarity", "organization", "grammar", "conciseness"]:
            value = record[field]

            if type(value) is not int or value not in [1, 2, 3, 4]:
                errors.append(
                    f"Line {line_number}: Invalid {field} rating"
                )

        records.append(record)

print("\nADDITIONAL DATASET VALIDATION")
print("=============================")
print("Total records:", len(records))
print("Unique examples:", len(seen))
print("Errors found:", len(errors))

for error in errors:
    print(error)

if len(records) == 40 and not errors:
    print("\nAdditional dataset structure is valid!")
else:
    print("\nPlease fix the errors before merging.")