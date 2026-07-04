"""滑动窗口检测演示：在大图中扫描交通标志。
用法：python scripts/detect_demo.py --image street.jpg
依赖：torch, torchvision, pillow, opencv-python（可选）
"""
from __future__ import annotations

import argparse
from pathlib import Path

import torch
from PIL import Image

from src.models import build_model
from src.predictor import TrafficSignPredictor


def sliding_window_detect(
    predictor: TrafficSignPredictor,
    image: Image.Image,
    window_size: int = 64,
    stride: int = 32,
    scales: list[float] | None = None,
    threshold: float = 0.8,
):
    """滑动窗口 + 多尺度检测。"""
    if scales is None:
        scales = [0.5, 0.75, 1.0, 1.25, 1.5]

    detections = []
    w_img, h_img = image.size

    for scale in scales:
        ws = int(window_size * scale)
        st = int(stride * scale)

        for y in range(0, h_img - ws + 1, st):
            for x in range(0, w_img - ws + 1, st):
                crop = image.crop((x, y, x + ws, y + ws))
                preds = predictor.predict(crop, top_k=1)
                best = preds[0]

                if best["confidence"] >= threshold:
                    detections.append({
                        "box": (x, y, x + ws, y + ws),
                        "label": best["label"],
                        "conf": best["confidence"],
                    })

    return detections


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True, help="输入图片路径")
    parser.add_argument("--model", default="cnn", choices=["cnn", "mobilenet_v2"])
    parser.add_argument("--weights", help="权重路径，默认 models/{model}.pth")
    parser.add_argument("--window", type=int, default=64)
    parser.add_argument("--stride", type=int, default=32)
    parser.add_argument("--threshold", type=float, default=0.8)
    parser.add_argument("--output", default="outputs/detection_result.jpg")
    args = parser.parse_args()

    weights = args.weights or f"models/{args.model}.pth"
    predictor = TrafficSignPredictor(args.model, weights)

    image = Image.open(args.image).convert("RGB")
    print(f"图片尺寸: {image.size}")

    detections = sliding_window_detect(
        predictor, image,
        window_size=args.window,
        stride=args.stride,
        threshold=args.threshold,
    )

    print(f"检测到 {len(detections)} 个交通标志:")
    for d in detections:
        print(f"  位置 {d['box']} | {d['label']} | 置信度 {d['conf']:.2%}")

    # 可视化（需要 PIL 即可，不依赖 opencv）
    from PIL import ImageDraw, ImageFont

    draw = ImageDraw.Draw(image)
    for d in detections:
        x1, y1, x2, y2 = d["box"]
        draw.rectangle([x1, y1, x2, y2], outline="red", width=3)
        draw.text((x1, y1 - 15), f"{d['label']} ({d['conf']:.0%})", fill="red")

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    image.save(args.output)
    print(f"结果已保存: {args.output}")


if __name__ == "__main__":
    main()
