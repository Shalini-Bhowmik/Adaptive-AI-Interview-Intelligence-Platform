
import json
from pathlib import Path

import torch
import torch.nn.functional as F
from transformers import AutoTokenizer

from .communication_model import CommunicationQualityModel


MODEL_DIR = Path(__file__).resolve().parents[2] / "communication_model_v2"

LABELS = {
    0: "Poor",
    1: "Needs Improvement",
    2: "Good",
    3: "Excellent"
}


def load_communication_model():
    # Read model configuration
    with open(MODEL_DIR / "config.json", "r", encoding="utf-8") as file:
        config = json.load(file)

    # Use CPU for local inference
    device = torch.device("cpu")

    # Load tokenizer from local files
    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_DIR / "tokenizer",
        local_files_only=True
    )

    # Build model using the exported local encoder
    model = CommunicationQualityModel(
        encoder_path=str(MODEL_DIR / "encoder"),
        dropout=config.get("dropout", 0.3)
    )

    # Load the trained V2 weights
    weights = torch.load(
        MODEL_DIR / "model_weights.pth",
        map_location=device,
        weights_only=True
    )

    # Strict verification: all model parameters must match
    model.load_state_dict(weights, strict=True)

    model.to(device)
    model.eval()

    print("Communication Quality Model V2 loaded successfully.")
    print("Device:", device)
    print("Strict weight verification: PASSED")

    return model, tokenizer, device, config


def evaluate_communication(text, model, tokenizer, device, config):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Answer text cannot be empty.")

    max_length = config.get("max_length", 128)

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding="max_length",
        max_length=max_length
    )

    input_ids = inputs["input_ids"].to(device)
    attention_mask = inputs["attention_mask"].to(device)

    with torch.inference_mode():
        logits = model(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        results = {}

        for dimension, scores in logits.items():
            probabilities = F.softmax(scores, dim=1)[0]

            predicted_class = int(torch.argmax(probabilities).item())

            results[dimension] = {
                "score": predicted_class + 1,
                "label": LABELS[predicted_class],
                "confidence": round(
                    float(probabilities[predicted_class].item()), 4
                )
            }

    return results
