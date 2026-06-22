from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support


def compute_metrics(y_true: list[int], y_pred: list[int]) -> dict:
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true,
        y_pred,
        average="macro",
        zero_division=0,
    )
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def save_metrics_row(model_name: str, metrics: dict, output_path: str | Path = "outputs/metrics.csv") -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    row = {"model": model_name, **metrics}

    if output_path.exists():
        df = pd.read_csv(output_path)
        df = df[df["model"] != model_name]
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])
    df.to_csv(output_path, index=False)


def save_history(history: list[dict], output_path: str | Path) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(history, indent=2), encoding="utf-8")


def plot_confusion_matrix(
    y_true: list[int],
    y_pred: list[int],
    output_path: str | Path = "outputs/confusion_matrix.png",
    max_classes: int = 43,
) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    labels = list(range(max_classes))
    matrix = confusion_matrix(y_true, y_pred, labels=labels)
    size = 12 if max_classes > 20 else 8

    plt.figure(figsize=(size, size))
    sns.heatmap(matrix, cmap="Blues", square=True, cbar=True)
    plt.xlabel("Predicted")
    plt.ylabel("True")
    plt.title("Confusion Matrix")
    plt.tight_layout()
    plt.savefig(output_path, dpi=160)
    plt.close()


def plot_metric_comparison(metrics_path: str | Path = "outputs/metrics.csv", output_path: str | Path = "outputs/model_comparison.png") -> None:
    metrics_path = Path(metrics_path)
    output_path = Path(output_path)
    if not metrics_path.exists():
        return

    df = pd.read_csv(metrics_path)
    value_cols = [col for col in ["accuracy", "precision", "recall", "f1"] if col in df.columns]
    if not value_cols:
        return

    plot_df = df.melt(id_vars="model", value_vars=value_cols, var_name="metric", value_name="score")
    plt.figure(figsize=(10, 5.5))
    sns.barplot(data=plot_df, x="model", y="score", hue="metric")
    plt.ylim(0, 1)
    plt.title("Model Performance Comparison")
    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=160)
    plt.close()
