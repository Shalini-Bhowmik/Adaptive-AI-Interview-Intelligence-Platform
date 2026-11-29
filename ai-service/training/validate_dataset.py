import json

file_path = "training/datasets/java_interview_data.jsonl"

valid_records = 0
invalid_records = 0

print("Validating Java interview dataset...\n")

with open(file_path, "r", encoding="utf-8") as file:

    for line_number, line in enumerate(file, start=1):

        try:
            record = json.loads(line)

            required_fields = [
                "instruction",
                "input",
                "output"
            ]

            for field in required_fields:
                if field not in record:
                    raise ValueError(
                        f"Missing field: {field}"
                    )

            valid_records += 1

        except Exception as error:
            invalid_records += 1
            print(f"Error on line {line_number}: {error}")

print("\n========== DATASET VALIDATION ==========")
print("Valid records:", valid_records)
print("Invalid records:", invalid_records)
print("Total records:", valid_records + invalid_records)

if invalid_records == 0:
    print("\nDataset format is valid!")
else:
    print("\nPlease fix the errors before training.")

print("========================================")