import json
import shutil
from pathlib import Path

folder = Path(__file__).parent

dataset_file = folder / "additional_communication_data_batch2.jsonl"
backup_file = folder / "additional_communication_data_batch2_before_correction.jsonl"

# Proposed clarity corrections, using JSONL line numbers.
# These ratings measure understandability, not technical correctness.

corrected_ratings = {
    1: 1,
    2: 2,
    3: 2,
    4: 2,
    5: 2,
    6: 2,
    7: 3,
    8: 2,
    9: 2,
    10: 2,
    11: 2,
    12: 2,
    13: 2,
    14: 2,
    15: 2,
    16: 3,
    17: 4,
    18: 4,
    19: 3,
    20: 4,
    21: 3,
    22: 4,
    23: 4,
    24: 3,
    25: 4,
    26: 4,
    27: 4,
    28: 4,
    29: 4,
    30: 4,
    31: 3,
    32: 4,
    33: 4,
    34: 4,
    35: 4,
    36: 3,
    37: 4,
    38: 4,
    39: 4,
    40: 3
}

# Read all records
with dataset_file.open("r", encoding="utf-8") as file:
    records = [json.loads(line) for line in file if line.strip()]

if len(records) != 40:
    raise ValueError("Expected exactly 40 records. No changes made.")

if len(corrected_ratings) != 40:
    raise ValueError("Correction mapping is incomplete.")

# Preserve the original Batch 2 file
if backup_file.exists():
    raise FileExistsError("Correction backup already exists. No changes made.")

shutil.copy2(dataset_file, backup_file)

# Update only clarity
for line_number, record in enumerate(records, start=1):
    record["clarity"] = corrected_ratings[line_number]

# Save corrected records
with dataset_file.open("w", encoding="utf-8") as file:
    for record in records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

print("\nBATCH 2 CLARITY CORRECTION")
print("=========================")
print("Total records:", len(records))
print("Rating 1:", sum(r["clarity"] == 1 for r in records))
print("Rating 2:", sum(r["clarity"] == 2 for r in records))
print("Rating 3:", sum(r["clarity"] == 3 for r in records))
print("Rating 4:", sum(r["clarity"] == 4 for r in records))
print("Backup created:", backup_file.exists())
print("Other ratings modified: No")
print("Correction completed!")