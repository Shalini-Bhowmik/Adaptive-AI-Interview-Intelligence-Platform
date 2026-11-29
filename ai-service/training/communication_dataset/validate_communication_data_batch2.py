import json
from pathlib import Path

folder = Path(__file__).parent
file_path = folder / "additional_communication_data_batch2.jsonl"

records = []
errors = []
seen = set()

with file_path.open("r", encoding="utf-8") as file:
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

        text = record["text"].strip().lower()

        if text in seen:
            errors.append(f"Line {line_number}: Duplicate")
        seen.add(text)

        for field in ["clarity", "organization", "grammar", "conciseness"]:
            value = record[field]

            if type(value) is not int or value not in [1, 2, 3, 4]:
                errors.append(f"Line {line_number}: Invalid {field}")

        records.append(record)

print("\nBATCH 2 VALIDATION")
print("==================")
print("Total records:", len(records))
print("Unique examples:", len(seen))
print("Errors found:", len(errors))

for error in errors:
    print(error)

if len(records) == 40 and not errors:
    print("\nBatch 2 structure is valid!")