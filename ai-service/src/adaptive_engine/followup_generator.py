
import os
import requests


QWEN_API_URL = os.getenv("QWEN_API_URL")
QWEN_API_KEY = os.getenv("QWEN_API_KEY")


def generate_adaptive_followup(
    question,
    expected_answer,
    candidate_answer,
    focus_concepts,
    reason
):

    if not QWEN_API_URL or not QWEN_API_KEY:
        raise ValueError(
            "Qwen API URL or API key is not configured."
        )

    payload = {
        "question": question,
        "expected_answer": expected_answer,
        "candidate_answer": candidate_answer,
        "focus_concepts": focus_concepts,
        "reason": reason
    }

    headers = {
        "x-api-key": QWEN_API_KEY
    }

    response = requests.post(
        QWEN_API_URL.rstrip("/") + "/generate-followup",
        json=payload,
        headers=headers,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    return result["followup_question"]
