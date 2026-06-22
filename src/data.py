from __future__ import annotations

from pathlib import Path
from typing import Iterable

from torch.utils.data import DataLoader, Subset
from torchvision.datasets import GTSRB

from src.transforms import get_eval_transform, get_train_transform


def _filter_classes(dataset: GTSRB, class_ids: Iterable[int] | None):
    if class_ids is None:
        return dataset
    selected = set(class_ids)
    indices = [idx for idx, (_, target) in enumerate(dataset) if int(target) in selected]
    return Subset(dataset, indices)


def get_gtsrb_loaders(
    data_dir: str | Path = "data/raw",
    batch_size: int = 64,
    num_workers: int = 2,
    class_ids: list[int] | None = None,
    download: bool = True,
):
    data_dir = Path(data_dir)

    train_dataset = GTSRB(
        root=str(data_dir),
        split="train",
        transform=get_train_transform(),
        download=download,
    )
    test_dataset = GTSRB(
        root=str(data_dir),
        split="test",
        transform=get_eval_transform(),
        download=download,
    )

    train_dataset = _filter_classes(train_dataset, class_ids)
    test_dataset = _filter_classes(test_dataset, class_ids)

    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=True,
    )
    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True,
    )
    return train_loader, test_loader
