import json
from pathlib import Path

OUTPUT_FILE = Path(__file__).parent / "additional_communication_data_batch3.jsonl"

data = [
    # CLARITY 1 - Poor (10 examples)
    {"text": "Class data and then function and private public thing is there and it happens.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2},
    {"text": "Process running and memory and then CPU and something is executed there.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3},
    {"text": "Database table key and row and it is same but different and unique thing happens.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3},
    {"text": "Inheritance is when class and then parent child and things are coming and using it.", "clarity": 1, "organization": 2, "grammar": 2, "conciseness": 3},
    {"text": "The network sends and then address and packets are there and it goes to the other thing.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2},
    {"text": "Loop and function and again it is called and then the answer comes from the previous one.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2},
    {"text": "Machine learning data and prediction and it learns the things from the output and input.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3},
    {"text": "The exception is there and error happens and then it is handled by the thing in the code.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2},
    {"text": "Array index and values and storage is there and the elements are doing the access.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 3},
    {"text": "I did the task and then the problem was there and I tried things and it became like that.", "clarity": 1, "organization": 1, "grammar": 2, "conciseness": 2},

    # CLARITY 2 - Needs Improvement (20 examples)
    {"text": "Java has classes and objects and they are used to write programs and many methods are present.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 2},
    {"text": "A process is a program running in the system and threads are inside it and they do execution.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3},
    {"text": "Primary key is used in database tables and it is unique and helps to identify the records.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 3},
    {"text": "Polymorphism means different forms and Java uses it with methods and objects in different ways.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3},
    {"text": "A router connects networks and sends data packets and chooses where the data should go.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 3},
    {"text": "Recursion is a function calling itself and it keeps calling until the condition becomes true.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3},
    {"text": "Python list can store values and we can add and remove values and change them later.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3},
    {"text": "An operating system manages the computer and it handles memory and processes and files.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3},
    {"text": "A decision tree uses conditions and splits data into branches to make a prediction.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},
    {"text": "DNS changes website names into IP addresses and the browser uses the address to find servers.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 3},
    {"text": "I try to learn new topics by reading and watching videos and then I practise some examples.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3},
    {"text": "When I have many tasks, I make a list and try to finish them one by one based on importance.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 3},
    {"text": "Encapsulation combines data and methods in a class and private variables help protect the data.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},
    {"text": "An array stores multiple elements and each element can be accessed by its index number.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},
    {"text": "A database index helps search records faster but it also needs additional storage space.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},
    {"text": "I listen to my teammates and discuss the problem and then we try to decide what to do.", "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 3},
    {"text": "Machine learning models learn patterns from training data and use them to predict new results.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},
    {"text": "Exception handling uses try and catch blocks and helps the program deal with errors.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},
    {"text": "A linked list contains nodes and each node stores data and a reference to another node.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},
    {"text": "I want to join the company because I can learn new skills and work on real projects.", "clarity": 2, "organization": 3, "grammar": 3, "conciseness": 4},

    # CLARITY 3 - Good (5 examples)
    {"text": "Inheritance allows one class to acquire the properties and methods of another class, which supports code reuse.", "clarity": 3, "organization": 4, "grammar": 4, "conciseness": 4},
    {"text": "A process has its own memory space, while threads within a process share memory and execute smaller tasks.", "clarity": 3, "organization": 4, "grammar": 4, "conciseness": 3},
    {"text": "I handle pressure by identifying urgent tasks first, dividing larger tasks into smaller steps and tracking my progress.", "clarity": 3, "organization": 4, "grammar": 4, "conciseness": 4},
    {"text": "A primary key uniquely identifies each record in a table, while a foreign key links records between related tables.", "clarity": 3, "organization": 4, "grammar": 4, "conciseness": 4},
    {"text": "Overfitting occurs when a model learns the training data too closely and performs poorly on unseen data.", "clarity": 3, "organization": 4, "grammar": 4, "conciseness": 4},

    # CLARITY 4 - Excellent (5 examples)
    {"text": "Abstraction hides unnecessary implementation details and exposes only the essential features through a simple interface.", "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4},
    {"text": "A deadlock occurs when processes wait indefinitely for resources held by one another, preventing further execution.", "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4},
    {"text": "TCP provides reliable data transmission through acknowledgements, sequencing and retransmission of lost packets.", "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4},
    {"text": "Logistic regression estimates the probability of a class by applying the logistic function to a weighted combination of input features.", "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4},
    {"text": "When debugging, I reproduce the error, inspect the relevant code, identify the cause and test the fix with suitable cases.", "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4}
]


def main():
    if OUTPUT_FILE.exists():
        print("Output file already exists.")
        print("Please review it before replacing anything.")
        return

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for record in data:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("Batch 3 created successfully!")
    print("Total records:", len(data))

    print("\nClarity distribution:")
    for rating in range(1, 5):
        count = sum(item["clarity"] == rating for item in data)
        print(f"Rating {rating}: {count}")

    print("\nFile:", OUTPUT_FILE)


if __name__ == "__main__":
    main()