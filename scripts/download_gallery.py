#!/usr/bin/env python3
"""从 Wikimedia Commons 下载德国交通标志标准图，生成图鉴图片集。

用法:
    python scripts/download_gallery.py              # 下载全部 43 类
    python scripts/download_gallery.py --size 300   # 指定图片宽度
    python scripts/download_gallery.py --skip-wiki  # 跳过 Wikimedia，只用 GTSRB 数据集

输出: outputs/gallery/ 目录下生成 0.png ~ 42.png，以及 gallery_grid.png 总览图。
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from configs.gallery_map import GALLERY_MAP
from configs.classes import GTSRB_CLASSES, NUM_CLASSES

OUTPUT_DIR = Path("outputs/gallery")

UA = "TrafficSignRecognition/1.0 (educational project; https://github.com)"


def search_wikimedia_file(zeichen: str) -> str | None:
    """通过 Wikimedia API 搜索标志文件的正确文件名，返回 File: 开头的文件名。"""
    api_url = (
        "https://commons.wikimedia.org/w/api.php"
        "?action=query&list=search"
        "&srnamespace=6&format=json&srlimit=10"
        "&srsearch=" + urllib.parse.quote(f'Zeichen {zeichen} StVO 2017')
    )
    try:
        req = urllib.request.Request(api_url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            results = data.get("query", {}).get("search", [])
            for r in results:
                title = r["title"]
                if not (title.startswith("File:Zeichen") and title.endswith(".svg")):
                    continue
                # 优先匹配 2017 版本（新版标志），其次匹配 StVO 版本
                if "StVO 2017" in title:
                    return title
            # 退而求其次：匹配任何 StVO 版本（排除 1992 旧版）
            for r in results:
                title = r["title"]
                if not (title.startswith("File:Zeichen") and title.endswith(".svg")):
                    continue
                if "StVO" in title and "1992" not in title:
                    return title
            # 最后兜底：任何匹配的
            for r in results:
                title = r["title"]
                if title.startswith("File:Zeichen") and title.endswith(".svg"):
                    return title
    except Exception:
        pass
    return None


def download_from_wikimedia(filename: str, size: int = 200) -> bytes | None:
    """通过 Wikimedia Special:FilePath 下载缩略图。"""
    # filename 是 "File:Zeichen_xxx.svg" 格式，提取纯文件名
    if filename.startswith("File:"):
        filename = filename[5:]
    url = (
        "https://commons.wikimedia.org/wiki/Special:FilePath/"
        + urllib.parse.quote(filename)
        + f"?width={size}"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as resp:
            if resp.status == 200:
                return resp.read()
    except urllib.error.HTTPError as e:
        if e.code != 404:
            print(f"    HTTP {e.code}")
    except Exception as e:
        print(f"    Error: {e}")
    return None


def extract_from_gtsrb(class_id: int) -> bytes | None:
    """从 GTSRB 测试集提取一张该类的样本图片，返回 PNG 字节。"""
    try:
        from torchvision.datasets import GTSRB
        from torchvision.transforms.functional import to_pil_image

        dataset = GTSRB(root="data/raw", split="test", transform=None, download=False)

        for img_tensor, label in dataset:
            if int(label) == class_id:
                img = to_pil_image(img_tensor)
                buf = io.BytesIO()
                img.save(buf, format="PNG")
                return buf.getvalue()
    except Exception as e:
        print(f"    GTSRB error: {e}")
    return None


def make_gallery_grid(gallery_dir: Path, grid_path: Path):
    """生成图鉴总览网格图 (8 列)。"""
    try:
        from PIL import ImageDraw, ImageFont
    except ImportError:
        from PIL import ImageDraw
        ImageFont = None

    images = []
    for class_id in range(NUM_CLASSES):
        img_path = gallery_dir / f"{class_id}.png"
        if img_path.exists():
            images.append(Image.open(img_path))
        else:
            images.append(Image.new("RGB", (200, 200), color=(220, 220, 220)))

    cols = 8
    rows = (len(images) + cols - 1) // cols
    cell_w, cell_h = 200, 240

    grid = Image.new("RGB", (cols * cell_w, rows * cell_h), color=(255, 255, 255))

    try:
        font = ImageFont.truetype("arial.ttf", 12)
    except Exception:
        font = ImageFont.load_default() if ImageFont else None

    draw = ImageDraw.Draw(grid)
    for idx, img in enumerate(images):
        row, col = divmod(idx, cols)
        x, y = col * cell_w, row * cell_h
        thumb = img.copy()
        thumb.thumbnail((cell_w - 10, cell_h - 30))
        tx = x + (cell_w - thumb.width) // 2
        ty = y + (cell_h - 30 - thumb.height) // 2
        grid.paste(thumb, (tx, ty))

        short_label = f"#{idx}"
        bbox = draw.textbbox((0, 0), short_label, font=font) if font else (0, 0, 20, 10)
        text_w = bbox[2] - bbox[0]
        draw.text(
            (x + (cell_w - text_w) // 2, y + cell_h - 20),
            short_label,
            fill=(60, 60, 60),
            font=font,
        )

    grid.save(grid_path)
    print(f"Grid saved: {grid_path}")


def main():
    parser = argparse.ArgumentParser(description="Download GTSRB gallery images")
    parser.add_argument("--size", type=int, default=200, help="Image width in pixels")
    parser.add_argument("--class-ids", type=str, default=None,
                        help="Comma-separated class IDs (default: all 43)")
    parser.add_argument("--skip-wiki", action="store_true",
                        help="Skip Wikimedia, use GTSRB dataset only")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if args.class_ids:
        class_ids = [int(x) for x in args.class_ids.split(",")]
    else:
        class_ids = list(range(NUM_CLASSES))

    wiki_ok = 0
    gtsrb_ok = 0
    failed = 0

    print(f"Downloading gallery images (size={args.size}px)...")
    print(f"Output: {OUTPUT_DIR.resolve()}")
    print()

    for class_id in class_ids:
        zeichen, desc = GALLERY_MAP[class_id]
        label = GTSRB_CLASSES[class_id]
        out_path = OUTPUT_DIR / f"{class_id}.png"
        print(f"[{class_id:2d}] {label}  (Zeichen {zeichen})")

        png_data = None
        source = ""

        if not args.skip_wiki:
            # 策略 1: 尝试简单文件名
            png_data = download_from_wikimedia(f"Zeichen_{zeichen}.svg", args.size)
            if png_data:
                source = f"Wikimedia (direct)"

            # 策略 2: 搜索正确文件名
            if png_data is None:
                found = search_wikimedia_file(zeichen)
                if found:
                    png_data = download_from_wikimedia(found, args.size)
                    if png_data:
                        source = f"Wikimedia (search)"
                time.sleep(0.3)  # 避免被限流

        # 策略 3: GTSRB 数据集兜底
        if png_data is None:
            print("    Wikimedia miss, trying GTSRB dataset...")
            png_data = extract_from_gtsrb(class_id)
            if png_data:
                source = "GTSRB dataset"

        if png_data:
            out_path.write_bytes(png_data)
            if "Wikimedia" in source:
                wiki_ok += 1
            else:
                gtsrb_ok += 1
            print(f"  [OK] {source}")
        else:
            failed += 1
            print(f"  [FAIL] 无可用图片")

        # 限流：Wikimedia 请求之间加延迟
        if not args.skip_wiki:
            time.sleep(0.3)
        print()

    # 生成总览图
    print("=" * 50)
    print(f"结果: {wiki_ok} Wikimedia, {gtsrb_ok} GTSRB, {failed} 失败")
    grid_path = OUTPUT_DIR / "gallery_grid.png"
    make_gallery_grid(OUTPUT_DIR, grid_path)


if __name__ == "__main__":
    main()
