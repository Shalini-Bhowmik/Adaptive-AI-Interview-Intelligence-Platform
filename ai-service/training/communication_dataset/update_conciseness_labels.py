import json
from pathlib import Path

file_path = Path(__file__).parent / "communication_data.jsonl"

changes = {
    "Python is easy. Python is simple. Python has libraries. Python is used in many fields. Python is popular.": (1, 2),

    "DNS domain. IP address. Browser. Server. It is used when opening websites and names are there.": (2, 4),

    "Try except finally. Exception. Cleanup. It handles errors and the code continues sometimes.": (2, 4),

    "Decision tree. Split. Conditions. Leaves. Prediction. Data is divided and the result comes.": (2, 4),

    "Index database search. Storage required. Writing operations can be slower. It helps retrieval.": (3, 4)
}

lines = file_path.read_text(encoding="utf-8").splitlines()

updated = 0

for i, line in enumerate(lines):
    if not line.strip():
        continue

    record = json.loads(line)
    answer = record["text"]

    if answer in changes:
        old_rating, new_rating = changes[answer]

        if record["conciseness"] == old_rating:
            record["conciseness"] = new_rating
            lines[i] = json.dumps(record, ensure_ascii=False)
            updated += 1
            print(f"Updated record on line {i + 1}: {old_rating} -> {new_rating}")

file_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\nTotal ratings updated:", updated)
print("Conciseness label update completed!")