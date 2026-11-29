import json
from pathlib import Path

FOLDER = Path(__file__).parent

MAIN_FILE = FOLDER / "communication_data.jsonl"
BATCH_FILE = FOLDER / "additional_communication_data_batch3.jsonl"


def load_answers(file_path):
    answers = set()

    with file_path.open("r", encoding="utf-8") as file:
        for line in file:
            record = json.loads(line)
            answers.add(record["text"].strip().lower())

    return answers


def main():
    main_answers = load_answers(MAIN_FILE)
    batch_answers = load_answers(BATCH_FILE)

    duplicates = main_answers.intersection(batch_answers)

    print("\nBATCH 3 DUPLICATE CHECK")
    print("========================")
    print("Existing dataset records:", len(main_answers))
    print("Batch 3 records:", len(batch_answers))
    print("Duplicates found:", len(duplicates))

    if duplicates:
        print("\nDuplicate answers:")
        for answer in sorted(duplicates):
            print("-", answer)
    else:
        print("\nNo duplicates found!")
        print("Batch 3 is ready for label review.")


if __name__ == "__main__":
    main()