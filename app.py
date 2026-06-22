from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image

from configs.classes import GTSRB_CLASSES
from src.models import available_models
from src.predictor import TrafficSignPredictor, default_weights_path


st.set_page_config(
    page_title="Traffic Sign Recognition",
    layout="wide",
)


@st.cache_resource(show_spinner=False)
def load_predictor(model_name: str, weights_path: str):
    return TrafficSignPredictor(model_name=model_name, weights_path=weights_path)


def render_metric_table():
    metrics_path = Path("outputs/metrics.csv")
    if metrics_path.exists():
        metrics = pd.read_csv(metrics_path)
    else:
        metrics = pd.DataFrame(
            [
                {"model": "cnn", "accuracy": None, "precision": None, "recall": None, "f1": None, "note": "train first"},
                {"model": "resnet18", "accuracy": None, "precision": None, "recall": None, "f1": None, "note": "optional"},
                {"model": "mobilenet_v2", "accuracy": None, "precision": None, "recall": None, "f1": None, "note": "optional"},
            ]
        )
    st.dataframe(metrics, use_container_width=True, hide_index=True)


def render_output_image(path: str, caption: str):
    image_path = Path(path)
    if image_path.exists():
        st.image(str(image_path), caption=caption, use_container_width=True)
    else:
        st.info(f"{caption} will appear here after training/evaluation.")


st.title("Traffic Sign Recognition and Model Comparison")

left, right = st.columns([0.42, 0.58], gap="large")

with left:
    st.subheader("Prediction")
    model_name = st.selectbox("Model", available_models(), index=0)
    custom_weights = st.text_input("Weights path", value=str(default_weights_path(model_name)))
    uploaded = st.file_uploader("Upload a traffic sign image", type=["jpg", "jpeg", "png", "ppm"])

    if uploaded is not None:
        image = Image.open(uploaded)
        st.image(image, caption="Input image", use_container_width=True)

        weights_path = Path(custom_weights)
        if not weights_path.exists():
            st.warning(
                "No trained weights found for this model. Run train.py first, "
                "or point the weights path to an existing .pth file."
            )
        else:
            try:
                predictor = load_predictor(model_name, str(weights_path))
                predictions = predictor.predict(image, top_k=3)
                best = predictions[0]
                st.success(f"Top-1: {best['label']} ({best['confidence']:.2%})")
                st.dataframe(pd.DataFrame(predictions), use_container_width=True, hide_index=True)
            except Exception as exc:
                st.error(f"Prediction failed: {exc}")
    else:
        st.caption("Upload a traffic sign image to run inference.")

with right:
    st.subheader("Model Comparison")
    render_metric_table()

    chart_a, chart_b = st.columns(2)
    with chart_a:
        render_output_image("outputs/model_comparison.png", "Model metric comparison")
    with chart_b:
        render_output_image("outputs/confusion_matrix.png", "Confusion matrix")

st.divider()
st.subheader("Class Labels")
st.caption("GTSRB contains 43 traffic sign classes. The demo can be trained on all classes or a subset.")
st.dataframe(
    pd.DataFrame({"class_id": range(len(GTSRB_CLASSES)), "label": GTSRB_CLASSES}),
    use_container_width=True,
    hide_index=True,
)
