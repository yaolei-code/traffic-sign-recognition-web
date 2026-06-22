from __future__ import annotations

from pathlib import Path

import torch
from PIL import Image

from configs.classes import GTSRB_CLASSES
from src.models import build_model
from src.transforms import get_eval_transform


class TrafficSignPredictor:
    def __init__(self, model_name: str, weights_path: str | Path, device: str | None = None):
        self.model_name = model_name
        self.weights_path = Path(weights_path)
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.transform = get_eval_transform()
        self.model = build_model(model_name, pretrained=False).to(self.device)
        self._load_weights()
        self.model.eval()

    def _load_weights(self) -> None:
        checkpoint = torch.load(self.weights_path, map_location=self.device)
        state_dict = checkpoint.get("model_state_dict", checkpoint)
        self.model.load_state_dict(state_dict)

    @torch.no_grad()
    def predict(self, image: Image.Image, top_k: int = 3) -> list[dict]:
        image = image.convert("RGB")
        tensor = self.transform(image).unsqueeze(0).to(self.device)
        logits = self.model(tensor)
        probabilities = torch.softmax(logits, dim=1)[0]
        scores, indices = probabilities.topk(top_k)

        return [
            {
                "class_id": int(idx.item()),
                "label": GTSRB_CLASSES[int(idx.item())],
                "confidence": float(score.item()),
            }
            for score, idx in zip(scores, indices)
        ]


def default_weights_path(model_name: str) -> Path:
    return Path("models") / f"{model_name}.pth"
