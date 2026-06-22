from __future__ import annotations

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image

from src.transforms import get_eval_transform


class GradCAM:
    """Minimal Grad-CAM helper for a selected convolution layer."""

    def __init__(self, model: torch.nn.Module, target_layer: torch.nn.Module):
        self.model = model
        self.target_layer = target_layer
        self.activations = None
        self.gradients = None
        self.forward_handle = target_layer.register_forward_hook(self._save_activation)
        self.backward_handle = target_layer.register_full_backward_hook(self._save_gradient)

    def _save_activation(self, _module, _inputs, output):
        self.activations = output.detach()

    def _save_gradient(self, _module, _grad_input, grad_output):
        self.gradients = grad_output[0].detach()

    def close(self):
        self.forward_handle.remove()
        self.backward_handle.remove()

    def __call__(self, image: Image.Image, class_id: int | None = None) -> np.ndarray:
        transform = get_eval_transform()
        device = next(self.model.parameters()).device
        tensor = transform(image.convert("RGB")).unsqueeze(0).to(device)

        self.model.zero_grad(set_to_none=True)
        logits = self.model(tensor)
        if class_id is None:
            class_id = int(logits.argmax(dim=1).item())
        score = logits[:, class_id].sum()
        score.backward()

        weights = self.gradients.mean(dim=(2, 3), keepdim=True)
        cam = (weights * self.activations).sum(dim=1, keepdim=True)
        cam = F.relu(cam)
        cam = F.interpolate(cam, size=image.size[::-1], mode="bilinear", align_corners=False)
        cam = cam.squeeze().detach().cpu().numpy()
        cam = cam - cam.min()
        if cam.max() > 0:
            cam = cam / cam.max()
        return cam
