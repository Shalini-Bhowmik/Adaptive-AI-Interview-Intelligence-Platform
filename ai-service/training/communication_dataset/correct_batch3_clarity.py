import json
from pathlib import Path

FOLDER = Path(__file__).parent

INPUT_FILE = FOLDER / "additional_communication_data_batch3.jsonl"
BACKUP_FILE = FOLDER / "additional_communication_data_batch3_before_correction.jsonl"

# Example numbers are counted from 1.
# These answers are clearly understandable and should be rated 3.
RATING_3 = {
    11, 12, 13, 14, 15,
    16, 17, 18, 19, 20,
    21, 22, 23, 24, 25,
    26, 27, 28, 29, 30
}


def main():

    if BACKUP_FILE.exists():
        print("Backup already exists. Stopping to protect the original data.")
        return

    records = []

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            records.append(json.loads(line))

    # Preserve the original batch.
    BACKUP_FILE.write_text(
        INPUT_FILE.read_text(encoding="utf-8"),
        encoding="utf-8"
    )

    for example_number in RATING_3:
        records[example_number - 1]["clarity"] = 3

    with INPUT_FILE.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("Batch 3 clarity labels corrected!")
    print("Original batch backup created.")

    print("\nUpdated clarity distribution:")

    for rating in range(1, 5):
        count = sum(
            record["clarity"] == rating
            for record in records
        )
        print(f"Rating {rating}: {count}")


if __name__ == "__main__":
    main()