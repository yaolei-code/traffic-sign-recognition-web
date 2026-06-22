from __future__ import annotations

import importlib.util
import platform
import sys
from pathlib import Path


REQUIRED_PACKAGES = [
    "torch",
    "torchvision",
    "streamlit",
    "PIL",
    "numpy",
    "pandas",
    "sklearn",
    "matplotlib",
    "seaborn",
    "tqdm",
]


def package_status(package: str) -> str:
    return "OK" if importlib.util.find_spec(package) is not None else "MISSING"


def main() -> int:
    print("Traffic Sign Recognition Environment Check")
    print("=" * 48)
    print(f"Python: {sys.version.split()[0]}")
    print(f"Executable: {sys.executable}")
    print(f"Platform: {platform.platform()}")
    print()

    if sys.version_info < (3, 10):
        print("ERROR: Python 3.10 or newer is required.")
        return 1

    missing = []
    print("Packages:")
    for package in REQUIRED_PACKAGES:
        status = package_status(package)
        print(f"  {package:<12} {status}")
        if status == "MISSING":
            missing.append(package)

    print()
    for model_name in ["cnn", "resnet18", "mobilenet_v2"]:
        path = Path("models") / f"{model_name}.pth"
        print(f"Model weights {path}: {'FOUND' if path.exists() else 'NOT FOUND'}")

    print()
    if missing:
        print("Install dependencies with:")
        print("  pip install -r requirements.txt")
        return 1

    print("Environment looks ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
