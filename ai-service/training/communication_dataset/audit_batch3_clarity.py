import json
from pathlib import Path

FILE_PATH = Path(__file__).parent / "additional_communication_data_batch3.jsonl"

def audit_clarity():

    records = []

    with FILE_PATH.open("r", encoding="utf-8") as file:
        for line in file:
            records.append(json.loads(line))

    print("\nBATCH 3 CLARITY AUDIT")
    print("=====================")

    for rating in range(1, 5):

        print(f"\nRATING {rating}")
        print("-" * 45)

        for index, record in enumerate(records, start=1):

            if record["clarity"] == rating:
                print(f"\nExample {index}:")
                print("Answer:", record["text"])
                print("Clarity:", record["clarity"])


if __name__ == "__main__":
    audit_clarity()