"""Generate a polished architecture diagram for the traffic sign recognition system."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# ── Font for Chinese ─────────────────────────────────
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# ── Config ──────────────────────────────────────────
FIGSIZE = (18, 10)
BG = "#f8f9fc"
# Layer colors
C_DATA = "#e3f2fd"       # light blue
C_TRAIN = "#e8f5e9"      # light green
C_EVAL = "#fff3e0"       # light orange
C_INFER = "#fce4ec"      # light pink
C_WEB = "#f3e5f5"        # light purple
# Box colors
BOX_DATA = "#42a5f5"
BOX_TRAIN_BASE = "#78909c"
BOX_TRAIN_IMP = "#43a047"
BOX_EVAL = "#fb8c00"
BOX_INFER = "#ef5350"
BOX_WEB = "#8e24aa"
# Text
TEXT_DARK = "#263238"
TEXT_LIGHT = "#ffffff"
ARROW = "#546e7a"


def round_box(ax, xy, width, height, color, text="", text_color=TEXT_LIGHT, fontsize=11, fontweight="bold", alpha=0.95):
    """Draw a rounded box with centered text."""
    box = FancyBboxPatch(
        xy, width, height,
        boxstyle="round,pad=0.15", edgecolor="none",
        facecolor=color, alpha=alpha, zorder=3,
    )
    ax.add_patch(box)
    if text:
        ax.text(
            xy[0] + width / 2, xy[1] + height / 2, text,
            ha="center", va="center", fontsize=fontsize,
            fontweight=fontweight, color=text_color, zorder=4,
        )


def sub_box(ax, xy, width, height, color, text="", fontsize=8.5, alpha=0.85):
    """Draw a smaller sub-box inside a layer."""
    box = FancyBboxPatch(
        xy, width, height,
        boxstyle="round,pad=0.08", edgecolor="white",
        facecolor=color, alpha=alpha, linewidth=1.2, zorder=3,
    )
    ax.add_patch(box)
    if text:
        ax.text(
            xy[0] + width / 2, xy[1] + height / 2, text,
            ha="center", va="center", fontsize=fontsize,
            fontweight="normal", color=TEXT_LIGHT, zorder=4,
        )


def layer_bg(ax, xy, width, height, color, label="", fontsize=11):
    """Draw a layer background with a top-left label."""
    rect = FancyBboxPatch(
        xy, width, height,
        boxstyle="round,pad=0.3", edgecolor="none",
        facecolor=color, alpha=0.5, zorder=1,
    )
    ax.add_patch(rect)
    if label:
        ax.text(
            xy[0] + 0.45, xy[1] + height - 0.35, label,
            fontsize=fontsize, fontweight="bold", color=TEXT_DARK,
            va="top", ha="left", zorder=5,
        )


def arrow(ax, x1, y1, x2, y2, color=ARROW, lw=1.8):
    """Draw an arrow between two points."""
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="->", color=color, lw=lw,
                        connectionstyle="arc3,rad=0"),
        zorder=2,
    )


def main():
    fig, ax = plt.subplots(figsize=FIGSIZE)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 10)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    # ── Title ────────────────────────────────────────
    ax.text(9, 9.55, "交通标志识别系统 — 系统架构图",
            ha="center", va="center", fontsize=20, fontweight="bold", color=TEXT_DARK)
    ax.text(9, 9.10, "Traffic Sign Recognition System Architecture",
            ha="center", va="center", fontsize=11, color="#78909c")

    # ── Layer backgrounds ────────────────────────────
    # Data layer (left)
    layer_bg(ax, (0.3, 5.2), 3.8, 3.5, C_DATA, "数据层")
    # Training layer
    layer_bg(ax, (4.7, 5.2), 4.8, 3.5, C_TRAIN, "训练层")
    # Evaluation layer (top-right)
    layer_bg(ax, (10.1, 6.5), 3.5, 2.2, C_EVAL, "评估层")
    # Inference layer
    layer_bg(ax, (10.1, 3.8), 3.5, 2.2, C_INFER, "推理层")
    # Web layer (far right)
    layer_bg(ax, (14.2, 3.8), 3.5, 4.9, C_WEB, "展示层 (Streamlit)")

    # ── Data Layer ───────────────────────────────────
    round_box(ax, (0.7, 7.6), 3.0, 0.85, BOX_DATA,
              "GTSRB 数据集\n43 类 · 5 万+ 标注图片", fontsize=9.5)
    round_box(ax, (0.7, 5.8), 3.0, 0.75, "#64b5f6",
              "torchvision.datasets 自动下载", fontsize=9.5)
    round_box(ax, (0.7, 4.8), 3.0, 0.75, "#64b5f6",
              "预处理: 64×64 · 归一化 · 增强", fontsize=9.5)

    # ── Training Layer ───────────────────────────────
    round_box(ax, (5.1, 7.6), 3.9, 0.85, BOX_TRAIN_BASE,
              "CNN Baseline  自建三层卷积 · ~1.2M 参数", fontsize=9.5)
    round_box(ax, (5.1, 6.4), 3.9, 0.85, BOX_TRAIN_IMP,
              "MobileNetV2 改进模型  ImageNet 预训练 + 迁移学习", fontsize=9.5)
    round_box(ax, (5.1, 5.2), 3.9, 0.75, "#66bb6a",
              "train.py  命令行训练 · 多模型切换 · 历史记录", fontsize=9.5)

    # ── Evaluation Layer ─────────────────────────────
    round_box(ax, (10.4, 7.6), 2.8, 0.85, BOX_EVAL,
              "evaluate.py\n指标计算 + 可视化", fontsize=9.5)

    # ── Inference Layer ──────────────────────────────
    round_box(ax, (10.4, 4.9), 2.8, 0.85, BOX_INFER,
              "src/predictor.py\n模型加载 · Top-K 推理", fontsize=9.5)

    # ── Web Layer ────────────────────────────────────
    round_box(ax, (14.6, 7.6), 2.6, 0.85, BOX_WEB,
              "用户上传 / 选择样例", fontsize=9.5)
    round_box(ax, (14.6, 6.3), 2.6, 0.85, "#ab47bc",
              "Top-3 预测 + 置信度", fontsize=9.5)
    round_box(ax, (14.6, 5.0), 2.6, 0.85, "#ab47bc",
              "模型对比面板\n指标表 + 对比图", fontsize=9.5)
    round_box(ax, (14.6, 3.7), 2.6, 0.85, "#ab47bc",
              "交通标志图鉴\n43 类标准标志", fontsize=9.5)

    # ── Arrows ───────────────────────────────────────
    # Data → Training
    arrow(ax, 3.7, 8.0, 5.1, 8.0)
    arrow(ax, 3.7, 6.8, 5.1, 6.8)

    # Training → Evaluation
    arrow(ax, 9.0, 8.0, 10.4, 8.0)
    arrow(ax, 9.0, 6.8, 10.4, 8.0)

    # Training → Inference
    arrow(ax, 9.0, 7.6, 10.4, 5.3)
    arrow(ax, 9.0, 6.4, 10.4, 5.3)

    # Inference → Web
    arrow(ax, 13.2, 5.3, 14.6, 8.0)
    arrow(ax, 13.2, 5.3, 14.6, 6.7)
    arrow(ax, 13.2, 5.3, 14.6, 5.4)
    arrow(ax, 13.2, 5.3, 14.6, 4.1)

    # ── Output indicators ────────────────────────────
    ax.text(12.0, 7.0, "metrics.csv\nconfusion_matrix.png", fontsize=7.5,
            color=TEXT_DARK, ha="center", va="top",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#fff9c4", alpha=0.8))

    # ── Legend ───────────────────────────────────────
    ax.text(0.5, 2.8, "■ Baseline 对照模型", fontsize=9, color=BOX_TRAIN_BASE, fontweight="bold")
    ax.text(6.0, 2.8, "■ 改进模型", fontsize=9, color=BOX_TRAIN_IMP, fontweight="bold")
    ax.text(11.5, 2.8, "准确率: 94.5% → 95.4%   F1: 92.6% → 93.4%",
            fontsize=9, color=TEXT_DARK)

    # ── Save ─────────────────────────────────────────
    out = "outputs/architecture_v2.png"
    fig.tight_layout(pad=0.5)
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor=BG, edgecolor="none")
    plt.close(fig)
    print(f"Saved → {out}")


if __name__ == "__main__":
    main()
