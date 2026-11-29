import json
from pathlib import Path

file_path = Path(__file__).parent / "communication_data.jsonl"

changes = {
    "Requirement coding testing. I did it and then the result was there. Problem solving is important.": (1, 2),

    "Database transaction. ACID. Work. Reliable. It is something that database does.": (1, 2)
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

        if record["clarity"] == old_rating:
            record["clarity"] = new_rating
            lines[i] = json.dumps(record, ensure_ascii=False)
            updated += 1
            print(
                f"Updated line {i + 1}: "
                f"Clarity {old_rating} -> {new_rating}"
            )

file_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\nTotal clarity ratings updated:", updated)
print("Clarity label update completed!")