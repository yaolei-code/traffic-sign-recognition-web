# 队友运行说明（整包版）

这份文档给队友使用。目标是：不用重新训练，直接在本地打开 Web 页面，演示交通标志识别系统。

## 1. 项目简介

项目名称：基于深度学习的交通标志识别与模型对比系统

本项目基于 GTSRB 交通标志数据集，实现 43 类交通标志识别。系统支持上传图片，选择 CNN baseline 或 MobileNetV2 改进模型，输出 Top-3 预测结果和置信度，并展示模型指标对比、混淆矩阵和交通标志类别图鉴。

当前完整 43 类训练结果：

| 模型 | Accuracy | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| CNN baseline | 94.51% | 93.60% | 92.63% | 92.63% |
| MobileNetV2 | 95.40% | 93.49% | 93.85% | 93.42% |

MobileNetV2 相比 CNN baseline 有提升，可作为改进算法结果。

## 2. 队友收到的文件夹应包含

请确认解压后的项目目录里有这些内容：

```text
app.py
train.py
evaluate.py
requirements.txt
README.md
configs/
src/
scripts/
docs/
assets/
models/
outputs/
```

其中最关键的是：

```text
models/cnn.pth
models/mobilenet_v2.pth
outputs/metrics.csv
outputs/confusion_matrix.png
outputs/model_comparison.png
assets/standard_signs/
```

如果这些文件缺失，Web 页面可能能打开，但不能完整演示预测和结果图。

## 3. 不需要包含的目录

这些目录不要从别人的电脑复制过来：

```text
.venv/
.git/
.idea/
__pycache__/
data/raw/
logs/
backup_8class_20260628-105612/
```

原因：

- `.venv/` 是个人电脑的虚拟环境，换电脑后路径可能失效。
- `data/raw/` 是训练数据，演示 Web 不需要。
- `logs/` 和 `backup_8class_20260628-105612/` 是开发过程文件。
- `.git/`、`.idea/`、`__pycache__/` 都不是运行系统必需内容。

## 4. 安装 Python

推荐使用 Python 3.10 或更新版本。

先在 PowerShell 里检查：

```powershell
python --version
```

如果显示 Python 3.10、3.11、3.12，都可以。

如果显示 Python 3.6 或更老版本，不要卸载旧 Python，直接安装一个新版本 Python 即可。旧实验不受影响，因为本项目会创建单独的虚拟环境。

## 5. 创建虚拟环境

在项目根目录打开 PowerShell：

```powershell
cd "你的项目目录"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
```

激活成功后，命令行前面会出现：

```text
(.venv)
```

如果提示不能运行 `Activate.ps1`，执行：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

## 6. 安装依赖

推荐使用清华镜像源：

```powershell
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
```

如果网络很好，也可以直接：

```powershell
pip install -r requirements.txt
```

安装完成后检查环境：

```powershell
python scripts/check_env.py
```

如果包都显示 `OK`，说明环境可用。

## 7. 启动 Web 页面

在已激活 `.venv` 的终端里运行：

```powershell
streamlit run app.py
```

浏览器打开：

```text
http://localhost:8501
```

首次启动 Streamlit 可能会询问邮箱，直接按 Enter 跳过即可。

停止系统：

```text
Ctrl + C
```

## 8. 演示时怎么操作

1. 打开 `http://localhost:8501`
2. 在左侧选择模型：
   - `cnn`
   - `mobilenet_v2`
3. 上传交通标志图片。
4. 查看最佳预测、Top-3 预测结果和置信度。
5. 右侧查看模型对比表、模型指标对比图和混淆矩阵。
6. 页面下方查看 43 类交通标志图鉴。

建议优先使用 GTSRB 风格的交通标志图片测试。网上找来的中国交通标志或训练集外类别可能会识别错误。

## 9. 为什么有些图片会识别错

本项目使用的是 GTSRB 数据集。GTSRB 是德国交通标志识别经典公开数据集，共 43 类，但它不包含所有国家和所有交通标志。

如果上传的图片不在这 43 类中，模型只能从已知 43 类里选择最接近的一类，因此可能误判。

如果上传的是非常清晰的标准图标，也可能因为它和 GTSRB 真实道路图片风格不同而误判。这属于数据分布差异。

页面下方的清晰图鉴主要用于帮助用户理解类别；模型实际训练和评估仍基于 GTSRB 真实道路图片。

## 10. 如果想重新训练

一般队友演示不需要重新训练。

如果确实要训练完整 43 类：

```powershell
python train.py --model cnn --epochs 5 --batch-size 64 --num-workers 0
python train.py --model mobilenet_v2 --epochs 5 --batch-size 64 --lr 0.0003 --num-workers 0
```

注意：

- 首次训练会自动下载 GTSRB 数据集到 `data/raw/`。
- CPU 训练可能需要较长时间。
- 重新训练会覆盖 `models/` 和 `outputs/` 中的结果。

## 11. 常见问题

| 问题 | 解决方式 |
| --- | --- |
| `python --version` 太旧 | 安装 Python 3.10+，不要卸载旧版本 |
| 激活 `.venv` 失败 | 运行 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` |
| pip 下载很慢 | 使用清华镜像源安装 |
| Web 页面打不开 | 确认终端里 `streamlit run app.py` 没报错 |
| 提示找不到模型权重 | 检查 `models/cnn.pth` 和 `models/mobilenet_v2.pth` 是否存在 |
| 上传图片识别错 | 检查图片是否属于 GTSRB 43 类，训练集外类别会被误判 |

## 12. 答辩时可以这样介绍

本项目实现了一个基于深度学习的交通标志识别与模型对比系统。系统使用 GTSRB 43 类交通标志数据集，构建 CNN baseline，并使用 MobileNetV2 迁移学习模型作为改进方法。实验结果显示，MobileNetV2 在 Accuracy 和 F1 指标上相比 CNN baseline 有提升。系统通过 Streamlit Web 页面支持图片上传、Top-3 预测、指标对比、混淆矩阵展示和交通标志类别图鉴，能够完成从模型训练到应用演示的完整流程。

