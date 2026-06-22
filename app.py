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


st.title("交通标志识别与模型对比系统")

left, right = st.columns([0.42, 0.58], gap="large")

with left:
    st.subheader("图片预测")
    model_name = st.selectbox("选择模型", available_models(), index=0)
    custom_weights = st.text_input("权重文件路径", value=str(default_weights_path(model_name)))
    uploaded = st.file_uploader("上传交通标志图片", type=["jpg", "jpeg", "png", "ppm"])

    if uploaded is not None:
        image = Image.open(uploaded)
        st.image(image, caption="上传图片", use_container_width=True)

        weights_path = Path(custom_weights)
        if not weights_path.exists():
            st.warning(
                "未找到该模型的训练权重，请先运行 train.py 训练模型，"
                "或在上面填写正确的 .pth 文件路径。"
            )
        else:
            try:
                predictor = load_predictor(model_name, str(weights_path))
                predictions = predictor.predict(image, top_k=3)
                # 中英双语标签映射
                cn_labels = {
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
                    "No passing veh over 3.5 tons": "禁止3.5吨以上车辆超车",
                    "Right-of-way at intersection": "路口优先通行",
                    "Priority road": "优先道路",
                    "Yield": "让行",
                    "Stop": "停车让行",
                    "No vehicles": "禁止通行",
                    "Veh over 3.5 tons prohibited": "禁止3.5吨以上车辆",
                    "No entry": "禁止驶入",
                    "General caution": "一般警告",
                    "Dangerous curve left": "左急弯",
                    "Dangerous curve right": "右急弯",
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
                    "End speed + passing limits": "解除限速超车",
                    "Turn right ahead": "前方右转",
                    "Turn left ahead": "前方左转",
                    "Ahead only": "直行",
                    "Go straight or right": "直行或右转",
                    "Go straight or left": "直行或左转",
                    "Keep right": "靠右行驶",
                    "Keep left": "靠左行驶",
                    "Roundabout mandatory": "环岛行驶",
                    "End of no passing": "解除禁止超车",
                    "End no passing veh > 3.5t": "解除3.5吨以上禁超",
                }
                # 翻译预测结果
                for p in predictions:
                    p["中文名称"] = cn_labels.get(p["label"], p["label"])
                best = predictions[0]
                st.success(f"最佳预测：{best['中文名称']}（置信度 {best['confidence']:.2%}）")
                result_df = pd.DataFrame(predictions)
                # 调整列顺序
                cols = ["class_id", "label", "中文名称", "confidence"]
                st.dataframe(result_df[cols], use_container_width=True, hide_index=True)
            except Exception as exc:
                st.error(f"预测失败：{exc}")
    else:
        st.caption("上传一张交通标志图片，即可开始识别。")

with right:
    st.subheader("模型对比")
    render_metric_table()

    chart_a, chart_b = st.columns(2)
    with chart_a:
        render_output_image("outputs/model_comparison.png", "模型指标对比图")
    with chart_b:
        render_output_image("outputs/confusion_matrix.png", "混淆矩阵")

st.divider()
st.subheader("交通标志类别表")
st.caption("GTSRB 数据集共 43 类交通标志。当前演示版本使用 8 类子集训练。")
cn_label_map = {
    "Speed limit (20km/h)": "限速20km/h", "Speed limit (30km/h)": "限速30km/h",
    "Speed limit (50km/h)": "限速50km/h", "Speed limit (60km/h)": "限速60km/h",
    "Speed limit (70km/h)": "限速70km/h", "Speed limit (80km/h)": "限速80km/h",
    "End of speed limit (80km/h)": "解除限速80km/h", "Speed limit (100km/h)": "限速100km/h",
    "Speed limit (120km/h)": "限速120km/h", "No passing": "禁止超车",
    "No passing veh over 3.5 tons": "禁止3.5吨以上车辆超车",
    "Right-of-way at intersection": "路口优先通行", "Priority road": "优先道路",
    "Yield": "让行", "Stop": "停车让行", "No vehicles": "禁止通行",
    "Veh over 3.5 tons prohibited": "禁止3.5吨以上车辆", "No entry": "禁止驶入",
    "General caution": "一般警告", "Dangerous curve left": "左急弯",
    "Dangerous curve right": "右急弯", "Double curve": "连续弯道",
    "Bumpy road": "颠簸路面", "Slippery road": "湿滑路面",
    "Road narrows on the right": "右侧变窄", "Road work": "道路施工",
    "Traffic signals": "交通信号灯", "Pedestrians": "注意行人",
    "Children crossing": "儿童过街", "Bicycles crossing": "自行车横穿",
    "Beware of ice/snow": "注意冰雪", "Wild animals crossing": "野生动物出没",
    "End speed + passing limits": "解除限速超车", "Turn right ahead": "前方右转",
    "Turn left ahead": "前方左转", "Ahead only": "直行",
    "Go straight or right": "直行或右转", "Go straight or left": "直行或左转",
    "Keep right": "靠右行驶", "Keep left": "靠左行驶",
    "Roundabout mandatory": "环岛行驶", "End of no passing": "解除禁止超车",
    "End no passing veh > 3.5t": "解除3.5吨以上禁超",
}
labels_df = pd.DataFrame({
    "类别编号": range(len(GTSRB_CLASSES)),
    "英文名称": GTSRB_CLASSES,
    "中文名称": [cn_label_map.get(name, name) for name in GTSRB_CLASSES],
})
st.dataframe(labels_df, use_container_width=True, hide_index=True)
