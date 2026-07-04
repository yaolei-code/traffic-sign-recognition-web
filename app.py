from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image

from configs.classes import GTSRB_CLASSES
from src.models import available_models
from src.predictor import TrafficSignPredictor, default_weights_path


st.set_page_config(
    page_title="交通标志识别系统",
    layout="wide",
)


@st.cache_resource(show_spinner=False)
def load_predictor(model_name: str, weights_path: str):
    return TrafficSignPredictor(model_name=model_name, weights_path=weights_path)


def render_metric_table():
    metrics_path = Path("outputs/metrics.csv")
    if metrics_path.exists():
        metrics = pd.read_csv(metrics_path)
        metrics = metrics.rename(columns={
            "model": "模型",
            "accuracy": "准确率",
            "precision": "精确率",
            "recall": "召回率",
            "f1": "F1分数",
            "loss": "损失",
        })
    else:
        metrics = pd.DataFrame(
            [
                {"模型": "CNN", "准确率": None, "精确率": None, "召回率": None, "F1分数": None, "备注": "待训练"},
                {"模型": "ResNet18", "准确率": None, "精确率": None, "召回率": None, "F1分数": None, "备注": "可选"},
                {"模型": "MobileNetV2", "准确率": None, "精确率": None, "召回率": None, "F1分数": None, "备注": "可选"},
            ]
        )
    st.dataframe(metrics, use_container_width=True, hide_index=True)


def render_output_image(path: str, caption: str):
    image_path = Path(path)
    if image_path.exists():
        st.image(str(image_path), caption=caption, use_container_width=True)
    else:
        st.info(f"{caption} 将在训练/评估后显示。")


def render_prediction(image: Image.Image, caption: str, model_name: str, weights_path: Path) -> None:
    st.image(image, caption=caption, use_container_width=True)

    if not weights_path.exists():
        st.warning(
            "未找到该模型的训练权重，请先运行 train.py 训练模型，"
            "或在上面填写正确的 .pth 文件路径。"
        )
        return

    try:
        predictor = load_predictor(model_name, str(weights_path))
        predictions = predictor.predict(image, top_k=3)
        for p in predictions:
            p["中文名称"] = CN_LABELS.get(p["label"], p["label"])

        best = predictions[0]
        if best["confidence"] < 0.8:
            st.warning(
                f"可能不是已知类别：当前最接近 {best['中文名称']}，"
                f"置信度 {best['confidence']:.2%}"
            )
        else:
            st.success(f"最佳预测：{best['中文名称']}（置信度 {best['confidence']:.2%}）")

        result_df = pd.DataFrame(predictions)
        cols = ["class_id", "label", "中文名称", "confidence"]
        st.dataframe(result_df[cols], use_container_width=True, hide_index=True)
    except Exception as exc:
        st.error(f"预测失败：{exc}")


def sample_image_path(class_id: int) -> Path | None:
    """返回该类别的标准标志图路径，按优先级查找多个目录。"""
    candidates = [
        Path("outputs/gallery") / f"{class_id}.png",
        Path("assets/standard_signs") / f"{class_id:05d}.png",
        Path("assets/class_samples") / f"{class_id:05d}.png",
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


# 中英双语标签映射（模块级别，供预测和画廊共用）
CN_LABELS = {
    "Speed limit (20km/h)": "限速20km/h",
    "Speed limit (30km/h)": "限速30km/h",
    "Speed limit (50km/h)": "限速50km/h",
    "Speed limit (60km/h)": "限速60km/h",
    "Speed limit (70km/h)": "限速70km/h",
    "Speed limit (80km/h)": "限速80km/h",
    "End of speed limit (80km/h)": "解除限速80km/h",
    "Speed limit (100km/h)": "限速100km/h",
    "Speed limit (120km/h)": "限速120km/h",
    "No passing": "禁止超车",
    "No passing for vehicles over 3.5 metric tons": "禁止3.5吨以上车辆超车",
    "Right-of-way at the next intersection": "路口优先通行",
    "Priority road": "优先道路",
    "Yield": "让行",
    "Stop": "停车让行",
    "No vehicles": "禁止通行",
    "Vehicles over 3.5 metric tons prohibited": "禁止3.5吨以上车辆",
    "No entry": "禁止驶入",
    "General caution": "一般警告",
    "Dangerous curve to the left": "左急弯",
    "Dangerous curve to the right": "右急弯",
    "Double curve": "连续弯道",
    "Bumpy road": "颠簸路面",
    "Slippery road": "湿滑路面",
    "Road narrows on the right": "右侧变窄",
    "Road work": "道路施工",
    "Traffic signals": "交通信号灯",
    "Pedestrians": "注意行人",
    "Children crossing": "儿童过街",
    "Bicycles crossing": "自行车横穿",
    "Beware of ice/snow": "注意冰雪",
    "Wild animals crossing": "野生动物出没",
    "End of all speed and passing limits": "解除限速超车",
    "Turn right ahead": "前方右转",
    "Turn left ahead": "前方左转",
    "Ahead only": "直行",
    "Go straight or right": "直行或右转",
    "Go straight or left": "直行或左转",
    "Keep right": "靠右行驶",
    "Keep left": "靠左行驶",
    "Roundabout mandatory": "环岛行驶",
    "End of no passing": "解除禁止超车",
    "End of no passing by vehicles over 3.5 metric tons": "解除3.5吨以上禁超",
}


st.title("交通标志识别与模型对比系统")

left, right = st.columns([0.42, 0.58], gap="large")

with left:
    st.subheader("图片预测")
    model_name = st.selectbox("选择模型", available_models(), index=0)
    custom_weights = st.text_input("权重文件路径", value=str(default_weights_path(model_name)))
    input_mode = st.radio(
        "选择输入方式",
        ["上传图片", "手机/电脑拍照", "测试样例"],
        horizontal=True,
    )

    # 测试样例选择
    sample_dir = Path("assets/samples")
    sample_files = sorted(
        sample_dir.glob("*.png") if sample_dir.exists() else [],
        key=lambda p: int(p.stem) if p.stem.isdigit() else 999,
    )
    sample_labels = ["（不选择）"] + [
        f"[{p.stem}] {CN_LABELS.get(GTSRB_CLASSES[int(p.stem)], GTSRB_CLASSES[int(p.stem)])}"
        for p in sample_files if p.stem.isdigit() and int(p.stem) < len(GTSRB_CLASSES)
    ]
    # 预测逻辑：拍照、上传和测试样例共用同一套模型推理流程。
    image = None
    image_caption = ""

    if input_mode == "手机/电脑拍照":
        camera_photo = st.camera_input("拍摄交通标志照片")
        if camera_photo is not None:
            image = Image.open(camera_photo)
            image_caption = "拍照图片"
        st.caption("拍照功能适合 localhost 或 HTTPS 环境；手机演示时尽量让交通标志占画面主体。")
    elif input_mode == "上传图片":
        uploaded = st.file_uploader("上传交通标志图片", type=["jpg", "jpeg", "png", "ppm"])
        if uploaded is not None:
            image = Image.open(uploaded)
            image_caption = "上传图片"
    else:
        sample_choice = st.selectbox("选择测试样例", sample_labels, index=0)
        if sample_choice != "（不选择）":
            class_id = int(sample_choice.split("]")[0].lstrip("["))
            sample_path = sample_dir / f"{class_id}.png"
            image = Image.open(sample_path)
            image_caption = f"测试样例 #{class_id}"

    if image is not None:
        render_prediction(image, image_caption, model_name, Path(custom_weights))
    else:
        if input_mode == "手机/电脑拍照":
            st.caption("点击上方拍照按钮，拍摄一张交通标志图片即可开始识别。")
        elif input_mode == "上传图片":
            st.caption("上传一张交通标志图片即可开始识别。")
        else:
            st.caption("从测试样例中选择一张图片即可开始识别。")

with right:
    st.subheader("模型对比")
    render_metric_table()

    chart_a, chart_b = st.columns(2)
    with chart_a:
        render_output_image("outputs/model_comparison.png", "模型指标对比图")
    with chart_b:
        render_output_image("outputs/confusion_matrix.png", "混淆矩阵")

st.divider()
st.subheader("交通标志类别图鉴")
st.caption("GTSRB 数据集共 43 类交通标志。当前演示版本使用完整 43 类训练。")
st.caption("下方图鉴为清晰标准风格示意图，用于帮助理解类别；模型训练和评估仍基于 GTSRB 真实道路图片。")

gallery_cols = st.columns(4)
for class_id, english_name in enumerate(GTSRB_CLASSES):
    with gallery_cols[class_id % 4]:
        with st.container(border=True):
            image_path = sample_image_path(class_id)
            if image_path is not None:
                st.image(str(image_path), use_container_width=True)
            else:
                st.info("暂无样例图")
            st.markdown(f"**{class_id:02d}｜{CN_LABELS.get(english_name, english_name)}**")
            st.caption(english_name)
