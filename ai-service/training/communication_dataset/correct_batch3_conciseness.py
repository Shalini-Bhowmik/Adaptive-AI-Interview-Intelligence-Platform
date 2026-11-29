import json
from pathlib import Path

FOLDER = Path(__file__).parent

INPUT_FILE = FOLDER / "additional_communication_data_batch3.jsonl"
BACKUP_FILE = FOLDER / "additional_communication_data_batch3_before_conciseness_correction.jsonl"

CORRECTIONS = {
    11: 3
}


def main():

    if BACKUP_FILE.exists():
        print("Backup already exists. Stopping.")
        return

    original = INPUT_FILE.read_text(encoding="utf-8")
    BACKUP_FILE.write_text(original, encoding="utf-8")

    records = [
        json.loads(line)
        for line in original.splitlines()
    ]

    for example_number, new_rating in CORRECTIONS.items():
        records[example_number - 1]["conciseness"] = new_rating

    with INPUT_FILE.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("Conciseness correction completed!")
    print("Backup created successfully.")

    print("\nUpdated conciseness distribution:")

    for rating in range(1, 5):
        count = sum(
            record["conciseness"] == rating
            for record in records
        )
        print(f"Rating {rating}: {count}")


if __name__ == "__main__":
    main()