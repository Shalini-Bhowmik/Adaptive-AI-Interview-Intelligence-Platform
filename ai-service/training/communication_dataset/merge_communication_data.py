import json
from pathlib import Path

folder = Path(__file__).parent

main_file = folder / "communication_data.jsonl"
additional_file = folder / "additional_communication_data.jsonl"
backup_file = folder / "communication_data_reviewed_backup.jsonl"

# Safety check: confirm backup exists
if not backup_file.exists():
    raise FileNotFoundError("Original backup not found!")

# Read both datasets
with main_file.open("r", encoding="utf-8") as file:
    original_records = [json.loads(line) for line in file if line.strip()]

with additional_file.open("r", encoding="utf-8") as file:
    new_records = [json.loads(line) for line in file if line.strip()]

# Check for duplicate text
existing_texts = {
    record["text"].strip().lower()
    for record in original_records
}

for record in new_records:
    normalized = record["text"].strip().lower()

    if normalized in existing_texts:
        raise ValueError(f"Duplicate found: {record['text']}")

    existing_texts.add(normalized)

# Append new records
with main_file.open("a", encoding="utf-8") as file:
    for record in new_records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

print("DATASET MERGE COMPLETED")
print("=======================")
print("Original records:", len(original_records))
print("New records added:", len(new_records))
print("Final records:", len(original_records) + len(new_records))
print("Backup preserved:", backup_file.exists())