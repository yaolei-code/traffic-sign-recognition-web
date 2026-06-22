from __future__ import annotations

import argparse
from pathlib import Path

import torch
import torch.nn as nn

from src.data import get_gtsrb_loaders
from src.metrics import compute_metrics, plot_confusion_matrix, plot_metric_comparison, save_metrics_row
from src.models import build_model
from train import parse_class_ids, run_epoch


def main():
    parser = argparse.ArgumentParser(description="Evaluate a trained traffic sign model.")
    parser.add_argument("--model", choices=["cnn", "resnet18", "mobilenet_v2"], default="cnn")
    parser.add_argument("--weights", default=None)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--data-dir", default="data/raw")
    parser.add_argument("--class-ids", default=None)
    parser.add_argument("--no-download", action="store_true")
    parser.add_argument("--num-workers", type=int, default=2)
    args = parser.parse_args()

    class_ids = parse_class_ids(args.class_ids)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    _, test_loader = get_gtsrb_loaders(
        data_dir=args.data_dir,
        batch_size=args.batch_size,
        num_workers=args.num_workers,
        class_ids=class_ids,
        download=not args.no_download,
    )

    model = build_model(args.model, pretrained=False).to(device)
    weights_path = Path(args.weights or f"models/{args.model}.pth")
    checkpoint = torch.load(weights_path, map_location=device)
    model.load_state_dict(checkpoint.get("model_state_dict", checkpoint))

    criterion = nn.CrossEntropyLoss()
    metrics, y_true, y_pred = run_epoch(model, test_loader, criterion, optimizer=None, device=device, train=False)
    save_metrics_row(args.model, metrics)
    plot_confusion_matrix(y_true, y_pred)
    plot_metric_comparison()

    print(metrics)


if __name__ == "__main__":
    main()
