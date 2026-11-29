
import json
import numpy as np
from pathlib import Path
from collections import Counter
from iterstrat.ml_stratifiers import MultilabelStratifiedShuffleSplit

# -----------------------------------------
# 1. File paths and settings
# -----------------------------------------

DATASET_DIR = Path(__file__).parent

SOURCE_FILE = DATASET_DIR / "communication_data_frozen.jsonl"

TRAIN_FILE = DATASET_DIR / "communication_train.jsonl"
VALIDATION_FILE = DATASET_DIR / "communication_validation.jsonl"
TEST_FILE = DATASET_DIR / "communication_test.jsonl"

RANDOM_STATE = 42

RATING_COLUMNS = [
    "clarity",
    "organization",
    "grammar",
    "conciseness"
]

NUMBER_OF_RATINGS = 4


# -----------------------------------------
# 2. Load frozen dataset
# -----------------------------------------

records = []

with open(SOURCE_FILE, "r", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            records.append(json.loads(line))

print("\nCOMMUNICATION DATASET SPLITTING")
print("================================")
print("Total records:", len(records))


# -----------------------------------------
# 3. Create multilabel representation
# -----------------------------------------

# Each record has four ratings.
# Each rating can have values 1, 2, 3 or 4.
#
# Therefore, we create 16 binary columns:
# 4 dimensions x 4 possible ratings.

labels = np.zeros(
    (len(records), len(RATING_COLUMNS) * NUMBER_OF_RATINGS),
    dtype=int
)

for row_index, record in enumerate(records):

    for dimension_index, column in enumerate(RATING_COLUMNS):

        rating = record[column]

        if not isinstance(rating, int) or rating not in range(1, 5):
            raise ValueError(
                f"Invalid rating in record {row_index + 1}: "
                f"{column} = {rating}"
            )

        column_index = (
            dimension_index * NUMBER_OF_RATINGS
            + rating - 1
        )

        labels[row_index, column_index] = 1


# -----------------------------------------
# 4. First split: 80% training, 20% temporary
# -----------------------------------------

first_split = MultilabelStratifiedShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=RANDOM_STATE
)

train_indices, temporary_indices = next(
    first_split.split(np.zeros(len(records)), labels)
)

train_records = [records[i] for i in train_indices]

temporary_records = [records[i] for i in temporary_indices]

temporary_labels = labels[temporary_indices]


# -----------------------------------------
# 5. Second split: 10% validation, 10% testing
# -----------------------------------------

second_split = MultilabelStratifiedShuffleSplit(
    n_splits=1,
    test_size=0.50,
    random_state=RANDOM_STATE
)

validation_indices, test_indices = next(
    second_split.split(
        np.zeros(len(temporary_records)),
        temporary_labels
    )
)

validation_records = [
    temporary_records[i] for i in validation_indices
]

test_records = [
    temporary_records[i] for i in test_indices
]


# -----------------------------------------
# 6. Save JSONL files
# -----------------------------------------

def save_jsonl(dataset, file_path):

    with open(file_path, "w", encoding="utf-8") as file:

        for record in dataset:
            file.write(
                json.dumps(record, ensure_ascii=False) + "\n"
            )


save_jsonl(train_records, TRAIN_FILE)
save_jsonl(validation_records, VALIDATION_FILE)
save_jsonl(test_records, TEST_FILE)


# -----------------------------------------
# 7. Display split sizes
# -----------------------------------------

print("\nSPLIT SUMMARY")
print("--------------------------------")

print("Training records:", len(train_records))
print("Validation records:", len(validation_records))
print("Testing records:", len(test_records))

total = (
    len(train_records)
    + len(validation_records)
    + len(test_records)
)

print("Total records:", total)


# -----------------------------------------
# 8. Display rating distributions
# -----------------------------------------

def show_rating_distribution(dataset_name, dataset):

    print(f"\n{dataset_name} RATING DISTRIBUTION")
    print("--------------------------------")

    for column in RATING_COLUMNS:

        counts = Counter(
            record[column] for record in dataset
        )

        print(f"\n{column.upper()}")

        for rating in range(1, 5):

            count = counts.get(rating, 0)

            percentage = (
                count / len(dataset) * 100
            )

            print(
                f"Rating {rating}: {count} "
                f"({percentage:.2f}%)"
            )


show_rating_distribution("TRAINING", train_records)

show_rating_distribution("VALIDATION", validation_records)

show_rating_distribution("TESTING", test_records)


# -----------------------------------------
# 9. Check for overlapping answers
# -----------------------------------------

train_texts = {record["text"] for record in train_records}
validation_texts = {record["text"] for record in validation_records}
test_texts = {record["text"] for record in test_records}

overlap = (
    train_texts & validation_texts
    | train_texts & test_texts
    | validation_texts & test_texts
)

print("\nOVERLAP CHECK")
print("--------------------------------")
print("Duplicate answers across splits:", len(overlap))


# -----------------------------------------
# 10. Final confirmation
# -----------------------------------------

print("\nDATASET SPLITTING COMPLETED")
print("================================")

print("Training file:", TRAIN_FILE.name)
print("Validation file:", VALIDATION_FILE.name)
print("Testing file:", TEST_FILE.name)

if total == len(records) and len(overlap) == 0:
    print("\nAll records assigned exactly once.")
    print("No answer overlap detected.")
else:
    print("\nWARNING: Please inspect the split.")

print("Original frozen dataset remains unchanged.")
