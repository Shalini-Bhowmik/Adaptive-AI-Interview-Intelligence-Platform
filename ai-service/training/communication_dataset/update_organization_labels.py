import json
from pathlib import Path

file_path = Path(__file__).parent / "communication_data.jsonl"

changes = {
    "Recursion means calling function again and again. It is used in programming and sometimes it can be useful.": (2, 3),

    "List and tuple are used to store data, one can change and one cannot, and they are both collections in Python.": (2, 3),

    "Teammate disagreement. I listen. Then talking. Problem. Solution. We worked and it was resolved.": (1, 2)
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

        if record["organization"] == old_rating:
            record["organization"] = new_rating
            lines[i] = json.dumps(record, ensure_ascii=False)
            updated += 1
            print(
                f"Updated line {i + 1}: "
                f"Organization {old_rating} -> {new_rating}"
            )

file_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\nTotal organization ratings updated:", updated)
print("Organization label update completed!")