from __future__ import annotations

import argparse
from pathlib import Path

import torch
import torch.nn as nn
from torch.optim import AdamW
from tqdm import tqdm

from src.data import get_gtsrb_loaders
from src.metrics import compute_metrics, plot_confusion_matrix, plot_metric_comparison, save_history, save_metrics_row
from src.models import build_model


def parse_class_ids(text: str | None) -> list[int] | None:
    if not text:
        return None
    return [int(item.strip()) for item in text.split(",") if item.strip()]


def run_epoch(model, loader, criterion, optimizer, device, train: bool):
    model.train(train)
    total_loss = 0.0
    y_true: list[int] = []
    y_pred: list[int] = []

    iterator = tqdm(loader, desc="train" if train else "eval", leave=False)
    for images, targets in iterator:
        images = images.to(device)
        targets = targets.to(device)

        with torch.set_grad_enabled(train):
            logits = model(images)
            loss = criterion(logits, targets)
            if train:
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

        total_loss += float(loss.item()) * images.size(0)
        predictions = logits.argmax(dim=1)
        y_true.extend(targets.detach().cpu().tolist())
        y_pred.extend(predictions.detach().cpu().tolist())

    metrics = compute_metrics(y_true, y_pred)
    metrics["loss"] = total_loss / max(1, len(loader.dataset))
    return metrics, y_true, y_pred


def main():
    parser = argparse.ArgumentParser(description="Train a traffic sign recognition model.")
    parser.add_argument("--model", choices=["cnn", "resnet18", "mobilenet_v2"], default="cnn")
    parser.add_argument("--epochs", type=int, default=5)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--data-dir", default="data/raw")
    parser.add_argument("--class-ids", default=None, help="Optional comma-separated class subset, e.g. 0,1,2,14,33")
    parser.add_argument("--no-download", action="store_true")
    parser.add_argument("--num-workers", type=int, default=2)
    parser.add_argument("--weights-out", default=None)
    args = parser.parse_args()

    class_ids = parse_class_ids(args.class_ids)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    train_loader, test_loader = get_gtsrb_loaders(
        data_dir=args.data_dir,
        batch_size=args.batch_size,
        num_workers=args.num_workers,
        class_ids=class_ids,
        download=not args.no_download,
    )

    model = build_model(args.model, pretrained=args.model != "cnn").to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = AdamW(model.parameters(), lr=args.lr, weight_decay=1e-4)

    best_f1 = -1.0
    history: list[dict] = []
    weights_out = Path(args.weights_out or f"models/{args.model}.pth")
    weights_out.parent.mkdir(parents=True, exist_ok=True)

    for epoch in range(1, args.epochs + 1):
        train_metrics, _, _ = run_epoch(model, train_loader, criterion, optimizer, device, train=True)
        eval_metrics, y_true, y_pred = run_epoch(model, test_loader, criterion, optimizer, device, train=False)
        history.append({"epoch": epoch, "train": train_metrics, "eval": eval_metrics})

        print(
            f"epoch={epoch} "
            f"train_loss={train_metrics['loss']:.4f} "
            f"eval_acc={eval_metrics['accuracy']:.4f} "
            f"eval_f1={eval_metrics['f1']:.4f}"
        )

        if eval_metrics["f1"] > best_f1:
            best_f1 = eval_metrics["f1"]
            torch.save(
                {
                    "model": args.model,
                    "model_state_dict": model.state_dict(),
                    "class_ids": class_ids,
                    "metrics": eval_metrics,
                },
                weights_out,
            )
            save_metrics_row(args.model, eval_metrics)
            plot_confusion_matrix(y_true, y_pred)
            plot_metric_comparison()

    save_history(history, f"outputs/{args.model}_history.json")
    print(f"saved best weights to {weights_out}")


if __name__ == "__main__":
    main()
