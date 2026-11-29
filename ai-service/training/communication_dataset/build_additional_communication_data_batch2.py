import json
from pathlib import Path

folder = Path(__file__).parent

main_file = folder / "communication_data.jsonl"
previous_file = folder / "additional_communication_data.jsonl"
output_file = folder / "additional_communication_data_batch2.jsonl"

examples = [
    # CLARITY 1 - POOR (15 examples)

    {
        "text": "Class data thing and function there and private and then it is all one and maybe secure.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "Loop was going and then value and it stopped maybe because condition was something and I changed it.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2
    },
    {
        "text": "Database has tables and things and one is connected and then key is there and it works.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "Thread and process same running but different and memory is there and then execution happens.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "The model sees and learns and then it is more and the answer is not good because it knows too much.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2
    },
    {
        "text": "I did the task and then issue came and it was there and after that we did the thing to solve it.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2
    },
    {
        "text": "Function calls itself and then again and it is like going and condition and after that stop.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "Network sends and receives and IP and address and then server is there and connection happens.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "The data is normal and repeated is less and table and relation and then it is good.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "I know Java and things are there and object is created and method and it happens in program.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "The array goes and index and value and then searching and it is found or not and then done.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2
    },
    {
        "text": "Exception is when something and try catch and finally and it does the error and program.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "I was with people and work was there and then we talked and it happened and the result came.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2
    },
    {
        "text": "The key is primary and foreign and one is table and other is connecting and data is there.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "It predicts and data is given and then learning is there and it gives the output from the thing.",
        "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2
    },

    # CLARITY 2 - NEEDS IMPROVEMENT (25 examples)

    {
        "text": "Java has classes and objects and we use them to write programs, but I cannot explain the exact difference clearly.",
        "clarity": 2, "organization": 2, "grammar": 4, "conciseness": 3
    },
    {
        "text": "A loop repeats statements and it is useful when we want to do the same work many times in a program.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "A database stores information in tables and we can search the information, update it and use it when required.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "A process is running program and thread is inside it, and both are used when computer executes tasks.",
        "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3
    },
    {
        "text": "Overfitting happens when the model learns training data too much and then it does not work properly on other data.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "I solve problems by trying different things and checking the result, but sometimes I am not sure which method is best.",
        "clarity": 2, "organization": 2, "grammar": 4, "conciseness": 2
    },
    {
        "text": "Recursion is when a function calls itself and it continues until the condition becomes false or the base condition is reached.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "An IP address identifies a device on a network and it helps devices communicate, but there are different types of addresses.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "Normalization reduces repeated data in database tables and makes the database better, especially when there is a lot of information.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "Inheritance allows one class to use properties from another class and it is helpful because we do not need to write everything again.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 2
    },
    {
        "text": "Binary search checks the middle element and then searches one side, and it is faster when the array is sorted.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "Exception handling is used when errors happen and we write try and catch blocks so the program can handle them.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "I worked with my teammates and we shared ideas, but sometimes we had different opinions about how to complete the work.",
        "clarity": 2, "organization": 2, "grammar": 4, "conciseness": 3
    },
    {
        "text": "A primary key identifies a row and a foreign key connects tables, and both are important for database relationships.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "Machine learning uses data to learn patterns and make predictions, but the result depends on the data used for learning.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "An object is created from a class and it contains data and methods, and we use objects to work with the class.",
        "clarity": 2, "organization": 2, "grammar": 4, "conciseness": 2
    },
    {
        "text": "A stack follows last in first out and we can push and pop elements, which means the latest element comes out first.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "An operating system manages hardware and software resources and helps applications run, but it performs many other tasks too.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "TCP provides reliable communication and checks whether data reaches the destination, while UDP is used when speed is important.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "A tuple stores multiple values and it cannot be changed after creation, which makes it different from a list in Python.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "I want to join the company because I want to learn new technologies and work with people, and also improve my skills.",
        "clarity": 2, "organization": 2, "grammar": 4, "conciseness": 2
    },
    {
        "text": "A deadlock happens when processes wait for resources held by each other and none of them can continue execution.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "A decision tree makes decisions using conditions and splits the data into branches until it reaches a prediction.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 3
    },
    {
        "text": "Polymorphism means one thing can take different forms and it allows the same method name to behave differently in different situations.",
        "clarity": 2, "organization": 3, "grammar": 4, "conciseness": 2
    },
    {
        "text": "When I face a new problem, I first try to understand it and then search for a solution, but I may need help sometimes.",
        "clarity": 2, "organization": 2, "grammar": 4, "conciseness": 2
    }
]


def normalize(text):
    return " ".join(text.lower().split())


# Load existing texts from both datasets
existing_texts = set()

for dataset_file in [main_file, previous_file]:
    with dataset_file.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                record = json.loads(line)
                existing_texts.add(normalize(record["text"]))


if output_file.exists() and output_file.stat().st_size > 0:
    raise FileExistsError(
        "Batch 2 output already contains data. It was not overwritten."
    )

accepted = []

for record in examples:
    if normalize(record["text"]) in existing_texts:
        continue

    if any(
        type(record[field]) is not int or record[field] not in [1, 2, 3, 4]
        for field in ["clarity", "organization", "grammar", "conciseness"]
    ):
        raise ValueError("Invalid rating found.")

    accepted.append(record)
    existing_texts.add(normalize(record["text"]))


with output_file.open("w", encoding="utf-8") as file:
    for record in accepted:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")


print("\nCOMMUNICATION DATASET - BATCH 2")
print("================================")
print("Examples prepared:", len(examples))
print("New examples accepted:", len(accepted))
print("Duplicates skipped:", len(examples) - len(accepted))
print("Clarity rating 1:", sum(r["clarity"] == 1 for r in accepted))
print("Clarity rating 2:", sum(r["clarity"] == 2 for r in accepted))
print("Output file:", output_file.name)
print("Main dataset modified: No")