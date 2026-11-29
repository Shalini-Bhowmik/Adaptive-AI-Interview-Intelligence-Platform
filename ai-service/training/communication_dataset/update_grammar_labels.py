import json
from pathlib import Path

DATASET_PATH = Path(__file__).parent / "communication_data.jsonl"
BACKUP_PATH = Path(__file__).parent / "communication_data_before_grammar_update.jsonl"

if BACKUP_PATH.exists():
    print("Backup already exists. Stopping for safety.")
    raise SystemExit

records = []

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            records.append(json.loads(line))

# Preserve original dataset
BACKUP_PATH.write_text(
    DATASET_PATH.read_text(encoding="utf-8"),
    encoding="utf-8"
)

# Correct grammar label for line 430
records[429]["grammar"] = 4

with open(DATASET_PATH, "w", encoding="utf-8") as file:
    for record in records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

print("Grammar correction completed!")
print("Line 430: Grammar 3 -> 4")
print("Backup created:", BACKUP_PATH.name)