
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

ORIGINAL_FILE = BASE_DIR / "communication_data.jsonl"
OUTPUT_FILE = BASE_DIR / "additional_communication_data.jsonl"

# Each dimension is rated independently:
# 1 = Poor
# 2 = Needs Improvement
# 3 = Good
# 4 = Excellent

examples = [

    # JAVA AND OOP

    {
        "text": "Class is blueprint and object is thing and methods are there and data also and everything happens inside.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 3
    },
    {
        "text": "Encapsulation combines data and methods in a class. Access modifiers help control access to the data.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Inheritance. Parent. Child. Gets properties. Code reuse. Java.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 4
    },
    {
        "text": "Polymorphism allows one interface or method name to represent different behaviours. In Java, method overloading and overriding are examples.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Constructor are called when object is created and it initialize the object values.",
        "clarity": 3, "organization": 3, "grammar": 2, "conciseness": 4
    },

    # PYTHON

    {
        "text": "Python list can change after creation, but tuple cannot. Both are used to store collections of items.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Dictionary. Key. Value. Data. It stores and then we use it and get things.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 3
    },
    {
        "text": "A function is reusable code. We define it using def and call it whenever we need its functionality.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Python is easy and simple and it has many libraries and people use it and it is useful for many things and programming.",
        "clarity": 3, "organization": 2, "grammar": 3, "conciseness": 1
    },
    {
        "text": "Exception handling are used when program have errors and try except is there for handling it.",
        "clarity": 3, "organization": 3, "grammar": 1, "conciseness": 4
    },

    # DSA

    {
        "text": "Stack follows LIFO. The last element inserted is the first one removed. Push and pop are its basic operations.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Queue first and last and elements and then remove and insert and it is used in computer.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 2
    },
    {
        "text": "Binary search checks the middle element of a sorted array. It repeatedly halves the search range, giving O(log n) time complexity.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Recursion is when a function calls itself. It needs a base case to stop the recursive calls.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Linked list nodes. Data. Address. Next. It is connected and elements are there.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 4
    },

    # DBMS

    {
        "text": "Primary key uniquely identifies each row in a table. It cannot contain duplicate or null values.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Database is data and tables are there and DBMS manages it and it is used for storing information and retrieving it and many other things.",
        "clarity": 3, "organization": 2, "grammar": 3, "conciseness": 1
    },
    {
        "text": "Normalization reduces unnecessary data redundancy. It organizes tables into normal forms to improve data consistency.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Foreign key connects tables and it refers to primary key in another table.",
        "clarity": 3, "organization": 3, "grammar": 3, "conciseness": 4
    },
    {
        "text": "Transaction. ACID. Database. Reliable. Data. It happens and then it is completed.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 4
    },

    # OPERATING SYSTEMS

    {
        "text": "An operating system manages hardware, software, memory and processes. It also provides an interface for users and applications.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Process is program running and thread is small part and they are same but not same and operating system uses them.",
        "clarity": 2, "organization": 2, "grammar": 3, "conciseness": 2
    },
    {
        "text": "Deadlock occurs when processes wait indefinitely for resources held by one another. The system cannot make progress without intervention.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "CPU scheduling is used for selecting process and CPU gives execution and there are algorithms and process is waiting.",
        "clarity": 3, "organization": 2, "grammar": 2, "conciseness": 2
    },
    {
        "text": "Virtual memory. RAM. Disk. Pages. Process. It helps and memory is managed.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 4
    },

    # COMPUTER NETWORKS

    {
        "text": "DNS translates domain names into IP addresses so that browsers can locate the correct servers.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "HTTP is used for communication and HTTPS is secure and it has encryption and websites use both and browsers connect.",
        "clarity": 3, "organization": 3, "grammar": 3, "conciseness": 2
    },
    {
        "text": "IP address. Network. Device. Routing. It identifies things and data is sent.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 4
    },
    {
        "text": "TCP provides reliable, ordered data delivery. It uses acknowledgements and retransmission to handle lost packets.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Router is network device and it send packets between networks and choose route for data.",
        "clarity": 3, "organization": 3, "grammar": 2, "conciseness": 4
    },

    # MACHINE LEARNING

    {
        "text": "Supervised learning uses labelled training data. The model learns from input-output examples to predict outputs for new inputs.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Overfitting. Model learns training. New data. Prediction. It is not good and accuracy changes.",
        "clarity": 2, "organization": 2, "grammar": 2, "conciseness": 3
    },
    {
        "text": "Classification predicts categories, while regression predicts numerical values. Both are common supervised learning tasks.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Machine learning is computer learning from data and then it makes predictions and it is used everywhere and there are many algorithms and models.",
        "clarity": 3, "organization": 2, "grammar": 3, "conciseness": 1
    },
    {
        "text": "Decision tree splits data based on conditions. Branches represent decisions and leaf nodes provide predictions.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },

    # HR AND BEHAVIOURAL INTERVIEWS

    {
        "text": "My strength is teamwork. I listen to others, share ideas and complete my responsibilities within the agreed time.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "I am hardworking and I do things and I work and then I try and I want to improve and become successful.",
        "clarity": 3, "organization": 2, "grammar": 3, "conciseness": 1
    },
    {
        "text": "My weakness is public speaking. I am improving by practising presentations and speaking in group discussions.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    },
    {
        "text": "Team. Work. People. Ideas. I do and others do and then the task happens.",
        "clarity": 2, "organization": 1, "grammar": 2, "conciseness": 3
    },
    {
        "text": "I handled a project challenge by identifying the cause, discussing possible solutions with my teammates and testing the chosen solution.",
        "clarity": 4, "organization": 4, "grammar": 4, "conciseness": 4
    }
]


def load_existing_texts(path):
    existing = set()

    if not path.exists():
        return existing

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                record = json.loads(line)
                existing.add(record["text"].strip().lower())

    return existing


def main():

    if not ORIGINAL_FILE.exists():
        print("ERROR: Original communication dataset not found.")
        return

    if OUTPUT_FILE.exists() and OUTPUT_FILE.stat().st_size > 0:
        print("ERROR: Additional dataset file is not empty.")
        print("No data was changed.")
        return

    existing_texts = load_existing_texts(ORIGINAL_FILE)

    accepted = []
    duplicates = 0

    for record in examples:

        text = record["text"].strip()
        normalized = text.lower()

        if normalized in existing_texts:
            duplicates += 1
            continue

        ratings_valid = all(
            type(record[field]) is int and 1 <= record[field] <= 4
            for field in ["clarity", "organization", "grammar", "conciseness"]
        )

        if not text or not ratings_valid:
            print("Invalid record found. Stopping.")
            return

        accepted.append(record)
        existing_texts.add(normalized)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        for record in accepted:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("\nADDITIONAL COMMUNICATION DATASET")
    print("================================")
    print("Examples prepared:", len(accepted))
    print("Duplicates skipped:", duplicates)
    print("Output file:", OUTPUT_FILE.name)
    print("Original dataset modified: No")


if __name__ == "__main__":
    main()
