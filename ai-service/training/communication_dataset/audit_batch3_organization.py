import json
from pathlib import Path

FILE_PATH = Path(__file__).parent / "additional_communication_data_batch3.jsonl"

def audit_organization():

    with FILE_PATH.open("r", encoding="utf-8") as file:
        records = [json.loads(line) for line in file]

    print("\nBATCH 3 ORGANIZATION AUDIT")
    print("==========================")

    for rating in range(1, 5):
        print(f"\nRATING {rating}")
        print("-" * 45)

        for index, record in enumerate(records, start=1):
            if record["organization"] == rating:
                print(f"\nExample {index}:")
                print("Answer:", record["text"])
                print("Organization:", record["organization"])


if __name__ == "__main__":
    audit_organization()