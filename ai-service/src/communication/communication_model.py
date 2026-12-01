
import torch
import torch.nn as nn
from transformers import AutoModel


class CommunicationQualityModel(nn.Module):

    def __init__(self, encoder_path, dropout=0.3):
        super().__init__()

        # Load the locally exported DistilBERT encoder
        self.encoder = AutoModel.from_pretrained(
            encoder_path,
            local_files_only=True
        )

        hidden_size = self.encoder.config.hidden_size

        # Dropout used during training
        self.dropout = nn.Dropout(dropout)

        # Four independent classification heads
        self.heads = nn.ModuleDict({
            "clarity": nn.Linear(hidden_size, 4),
            "organization": nn.Linear(hidden_size, 4),
            "grammar": nn.Linear(hidden_size, 4),
            "conciseness": nn.Linear(hidden_size, 4)
        })

    def forward(self, input_ids, attention_mask):

        # Extract contextual representations
        outputs = self.encoder(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        # Use the [CLS] token representation
        pooled_output = outputs.last_hidden_state[:, 0, :]

        pooled_output = self.dropout(pooled_output)

        # Predict all four communication dimensions
        predictions = {}

        for dimension, head in self.heads.items():
            predictions[dimension] = head(pooled_output)

        return predictions
