import json
import os

input_file = "training/datasets/java_interview_data.jsonl"
output_file = "training/datasets/qwen_training_data.jsonl"

system_message = (
    "You are an experienced technical interviewer. "
    "Evaluate candidate answers accurately and fairly. "
    "Identify correct concepts, missing concepts, misconceptions, "
    "and suggest relevant adaptive follow-up questions. "
    "Give clear, constructive feedback. Do not assume an answer "
    "is correct merely because it contains technical keywords."
)

os.makedirs("training/datasets", exist_ok=True)

converted_count = 0

with open(input_file, "r", encoding="utf-8") as source, \
     open(output_file, "w", encoding="utf-8") as destination:

    for line_number, line in enumerate(source, start=1):
        if not line.strip():
            continue

        record = json.loads(line)

        messages = {
            "messages": [
                {
                    "role": "system",
                    "content": system_message
                },
                {
                    "role": "user",
                    "content": (
                        record["instruction"]
                        + "\n\n"
                        + record["input"]
                    )
                },
                {
                    "role": "assistant",
                    "content": record["output"]
                }
            ]
        }

        destination.write(
            json.dumps(messages, ensure_ascii=False) + "\n"
        )

        converted_count += 1

print("========== QWEN DATASET CONVERSION ==========")
print("Successfully converted records:", converted_count)
print("Output file:", output_file)
print("=============================================")