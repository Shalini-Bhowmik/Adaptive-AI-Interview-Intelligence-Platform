import json
from pathlib import Path

FOLDER = Path(__file__).parent

MAIN_FILE = FOLDER / "communication_data.jsonl"
BATCH_FILE = FOLDER / "additional_communication_data_batch3.jsonl"
BACKUP_FILE = FOLDER / "communication_data_before_batch3_merge.jsonl"


def load_records(file_path):
    with file_path.open("r", encoding="utf-8") as file:
        return [json.loads(line) for line in file]


def main():

    if BACKUP_FILE.exists():
        print("Backup already exists. Merge stopped for safety.")
        return

    main_records = load_records(MAIN_FILE)
    batch_records = load_records(BATCH_FILE)

    main_answers = {
        record["text"].strip().lower()
        for record in main_records
    }

    batch_answers = [
        record["text"].strip().lower()
        for record in batch_records
    ]

    if len(batch_records) != 40:
        print("Expected 40 Batch 3 records. Merge stopped.")
        return

    if len(batch_answers) != len(set(batch_answers)):
        print("Duplicates found inside Batch 3. Merge stopped.")
        return

    duplicates = main_answers.intersection(batch_answers)

    if duplicates:
        print("Duplicates found in the main dataset. Merge stopped.")
        for answer in duplicates:
            print(answer)
        return

    # Preserve the original main dataset.
    BACKUP_FILE.write_text(
        MAIN_FILE.read_text(encoding="utf-8"),
        encoding="utf-8"
    )

    combined_records = main_records + batch_records

    with MAIN_FILE.open("w", encoding="utf-8") as file:
        for record in combined_records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("\nBATCH 3 MERGE COMPLETED")
    print("=======================")
    print("Previous records:", len(main_records))
    print("Added records:", len(batch_records))
    print("Total records:", len(combined_records))
    print("Backup created:", BACKUP_FILE.name)


if __name__ == "__main__":
    main()