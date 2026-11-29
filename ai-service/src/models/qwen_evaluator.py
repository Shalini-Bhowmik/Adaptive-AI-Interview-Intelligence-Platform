
import os
import requests


QWEN_API_URL = os.getenv("QWEN_API_URL")
QWEN_API_KEY = os.getenv("QWEN_API_KEY")


def evaluate_with_qwen(
    question,
    expected_answer,
    candidate_answer
):

    if not QWEN_API_URL or not QWEN_API_KEY:
        raise ValueError(
            "Qwen API URL or API key is not configured."
        )

    payload = {
        "question": question,
        "expected_answer": expected_answer,
        "candidate_answer": candidate_answer
    }

    headers = {
        "x-api-key": QWEN_API_KEY
    }

    response = requests.post(
        QWEN_API_URL.rstrip("/") + "/evaluate",
        json=payload,
        headers=headers,
        timeout=180
    )

    response.raise_for_status()

    return response.json()

if __name__ == "__main__":

    question = "What is encapsulation in Java?"

    expected_answer = """
    Encapsulation combines data and methods into a single unit
    and protects data using access modifiers.
    """

    candidate_answer = """
    Encapsulation combines data and methods into one unit
    and protects data using access modifiers.
    """

    print("Connecting to Qwen API...")

    result = evaluate_with_qwen(
        question,
        expected_answer,
        candidate_answer
    )

    print("\nQWEN EVALUATION RESULT")
    print("======================")
    print("Classification:", result["classification"])
    print("Explanation:", result["explanation"])
    print("Feedback:", result["feedback"])
