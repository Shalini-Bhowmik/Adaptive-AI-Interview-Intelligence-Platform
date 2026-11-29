import json
import shutil
from pathlib import Path

folder = Path(__file__).parent

main_file = folder / "communication_data.jsonl"
batch_file = folder / "additional_communication_data_batch2.jsonl"
backup_file = folder / "communication_data_before_batch2_merge.jsonl"

# Read main dataset
with main_file.open("r", encoding="utf-8") as file:
    original_records = [json.loads(line) for line in file if line.strip()]

# Read Batch 2
with batch_file.open("r", encoding="utf-8") as file:
    new_records = [json.loads(line) for line in file if line.strip()]

# Check record count
if len(new_records) != 40:
    raise ValueError("Expected exactly 40 new records. Merge cancelled.")

# Check duplicate answers
existing_texts = {
    " ".join(record["text"].lower().split())
    for record in original_records
}

batch_texts = set()

for record in new_records:
    normalized = " ".join(record["text"].lower().split())

    if normalized in existing_texts or normalized in batch_texts:
        raise ValueError(f"Duplicate found: {record['text']}")

    batch_texts.add(normalized)

    for field in ["clarity", "organization", "grammar", "conciseness"]:
        value = record[field]

        if type(value) is not int or value not in [1, 2, 3, 4]:
            raise ValueError(f"Invalid {field} rating.")

# Preserve current main dataset
if backup_file.exists():
    raise FileExistsError("Pre-merge backup already exists. Merge cancelled.")

shutil.copy2(main_file, backup_file)

# Append Batch 2
with main_file.open("a", encoding="utf-8") as file:
    for record in new_records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

print("\nBATCH 2 MERGE COMPLETED")
print("=======================")
print("Previous records:", len(original_records))
print("New records added:", len(new_records))
print("Final records:", len(original_records) + len(new_records))
print("Duplicate records:", 0)
print("Pre-merge backup preserved:", backup_file.exists())