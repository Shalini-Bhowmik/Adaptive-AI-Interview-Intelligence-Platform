import json
from pathlib import Path

DATASET_PATH = Path(__file__).parent / "communication_data.jsonl"

BACKUP_PATH = (
    Path(__file__).parent /
    "communication_data_before_conciseness_update.jsonl"
)

# Stop if a backup already exists
if BACKUP_PATH.exists():
    print("Backup already exists. Stopping for safety.")
    raise SystemExit

# Read dataset
with open(DATASET_PATH, "r", encoding="utf-8") as file:
    records = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

# Create backup before modifying anything
BACKUP_PATH.write_text(
    DATASET_PATH.read_text(encoding="utf-8"),
    encoding="utf-8"
)

# Line number: new conciseness rating
corrections = {
    396: 4,
    370: 1,
    443: 4,
    356: 1
}

# Apply corrections
for line_number, new_rating in corrections.items():
    old_rating = records[line_number - 1]["conciseness"]

    records[line_number - 1]["conciseness"] = new_rating

    print(
        f"Line {line_number}: "
        f"Conciseness {old_rating} -> {new_rating}"
    )

# Save updated dataset
with open(DATASET_PATH, "w", encoding="utf-8") as file:
    for record in records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

print("\nConciseness corrections completed!")
print("Total corrections:", len(corrections))
print("Backup created:", BACKUP_PATH.name)