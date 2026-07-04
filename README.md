# Traffic Sign Recognition Web System

基于深度学习的交通标志识别与模型对比系统。项目面向小学期“智能应用综合实习”，提供 CNN baseline、MobileNetV2 改进模型、指标对比和 Streamlit Web 演示；ResNet18 代码保留为可扩展模型。

## Project Goal

输入一张交通标志图片，系统输出交通标志类别、Top-3 置信度，并展示不同模型在测试集上的 Accuracy、Precision、Recall、F1、混淆矩阵和训练结果。

## Why This Fits the Course

- 实用性：交通标志识别可用于辅助驾驶、道路安全和智能交通场景。
- 科学性：核心问题是图像分类，可设置 baseline 和改进模型。
- 系统性：包含数据处理、模型训练、模型评估、Web 推理、指标可视化等模块。
- 考核性：用准确率、F1、混淆矩阵、训练曲线和推理效果进行量化验收。

## Model Design

| Role | Model | Purpose |
| --- | --- | --- |
| Baseline | Simple CNN | 自建小型卷积网络，作为基础对照 |
| Improved | MobileNetV2 | 使用轻量化网络提升部署友好性 |
| Extension | ResNet18 | 代码已支持，可在补充权重后扩展对比实验 |

## Project Structure

```text
traffic-sign-recognition-web/
├── app.py                    # Streamlit Web app
├── train.py                  # Train CNN / ResNet18 / MobileNetV2
├── evaluate.py               # Evaluate saved weights
├── configs/
│   └── classes.py            # GTSRB class labels
├── assets/
│   ├── samples/              # 43 real GTSRB sample images for quick demo
│   └── standard_signs/       # Clear sign gallery icons for Web display
├── src/
│   ├── data.py               # Dataset and DataLoader
│   ├── gradcam.py            # Grad-CAM helper
│   ├── metrics.py            # Metrics and plots
│   ├── models.py             # Model factory
│   ├── predictor.py          # Inference wrapper
│   └── transforms.py         # Image preprocessing
├── data/                     # Local dataset, ignored by Git
├── models/                   # Trained weights, ignored by Git
├── outputs/                  # Metrics and generated charts
└── docs/                     # Course planning notes
```

## Quick Start

Recommended runtime: Python 3.10 or newer.

Create a virtual environment and install dependencies:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If your computer already has an older Python, keep it unchanged and use Python 3.10/3.11 only inside this project virtual environment. See [Team reproduction guide](docs/team_setup.md).

Train the baseline CNN:

```powershell
python train.py --model cnn --epochs 5 --batch-size 64
```

Train an improved model:

```powershell
python train.py --model mobilenet_v2 --epochs 5 --batch-size 64 --lr 0.0003
```

Run the Web app:

```powershell
streamlit run app.py
```

Web demo supports three input modes:

- 手机/电脑拍照：调用浏览器摄像头拍摄交通标志照片并识别。
- 上传图片：上传本地图片进行识别。
- 测试样例：选择内置 GTSRB 样例快速演示。

For phone camera demos, open the Streamlit page on the phone and allow camera permission in the browser. If the browser blocks camera access on a plain `http://电脑IP:8501` address, use a deployed HTTPS address or a trusted tunnel for the live demo.

Cloud demo:

- http://168.144.141.97:9001
- Maintenance note: [Cloud deployment guide](docs/cloud_deployment.md)

For a fast smoke test, train on a small class subset first:

```powershell
python train.py --model cnn --epochs 2 --class-ids 0,1,2,14,17,33,34,35
```

## Deliverables for Course

- Baseline model result: CNN metrics and confusion matrix
- Improved model result: MobileNetV2 metrics
- Application system: Streamlit upload and prediction interface
- Technical report: problem definition, data, model design, system architecture, experiments
- Defense materials: PPT, screenshots, model comparison table, Q&A notes

## Course Docs

- [Continue context / handoff note](docs/continue_context.md)
- [Teammate handoff guide](docs/teammate_handoff.md)
- [Internship diary](docs/internship_diary.md)
- [Windows setup guide](docs/setup_windows.md)
- [Team reproduction guide](docs/team_setup.md)
- [Project plan](docs/project_plan.md)
- [Minimum delivery checklist](docs/minimum_delivery.md)
- [Architecture diagram](docs/architecture.md)
- [Defense Q&A card](docs/defense_qa.md)
- [Cloud deployment guide](docs/cloud_deployment.md)

## Notes

The GTSRB dataset is downloaded by `torchvision.datasets.GTSRB` when `train.py` runs with the default `--download` behavior. The data and trained weights are intentionally excluded from Git.
