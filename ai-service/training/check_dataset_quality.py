
import json
from collections import Counter

file_path = "training/datasets/java_interview_data.jsonl"

records = []

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        records.append(json.loads(line))

print("\n========== DATASET QUALITY REPORT ==========")

print("Total records:", len(records))

# Check empty fields
empty_records = []

for index, record in enumerate(records, start=1):
    for field in ["instruction", "input", "output"]:
        if not isinstance(record.get(field), str) or not record[field].strip():
            empty_records.append((index, field))

print("Empty fields:", len(empty_records))

# Check duplicate records
record_texts = [
    json.dumps(record, sort_keys=True, ensure_ascii=False)
    for record in records
]

duplicates = len(record_texts) - len(set(record_texts))

print("Duplicate records:", duplicates)

# Check topic coverage using simple keyword matching
topics = {
    "OOP": ["inheritance", "polymorphism", "encapsulation", "abstraction"],
    "Strings": ["string", "stringbuilder", "stringbuffer"],
    "Collections": ["hashmap", "arraylist", "linkedlist", "hashset", "treeset"],
    "Exception Handling": ["exception", "try-catch", "finally"],
    "Multithreading": ["thread", "synchronization", "deadlock"],
    "JDBC and Database": ["jdbc", "sql", "database", "transaction"],
    "DSA": ["recursion", "binary search", "sorting", "stack", "queue"],
}

print("\nTopic coverage:")

for topic, keywords in topics.items():
    count = 0

    for record in records:
        content = (
            record["instruction"] + " " +
            record["input"] + " " +
            record["output"]
        ).lower()

        if any(keyword in content for keyword in keywords):
            count += 1

    print(f"{topic}: {count} records")

print("\n============================================")

if not empty_records and duplicates == 0:
    print("Basic dataset quality checks passed.")
else:
    print("Please review the dataset quality issues.")
