# 项目继续上下文

这份文档用于换窗口、换工具、交给队友或之后继续开发时快速恢复上下文。

## 当前项目状态

项目名称：基于深度学习的交通标志识别与模型对比系统

当前状态：核心功能已经完成，已经达到并超过小学期中期检查和最小答辩演示要求。

已完成内容：

- Streamlit 中文 Web 页面
- 图片上传与 Top-3 预测
- CNN baseline 模型
- MobileNetV2 改进模型
- 完整 GTSRB 43 类训练
- 真实模型权重
- 真实指标表
- 混淆矩阵
- 模型指标对比图
- 43 类交通标志清晰图鉴
- 8 类旧版本备份

## 当前训练结果

训练数据：GTSRB 43 类完整训练。

| 模型 | Accuracy | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| CNN baseline | 94.51% | 93.60% | 92.63% | 92.63% |
| MobileNetV2 | 95.40% | 93.49% | 93.85% | 93.42% |

结论：MobileNetV2 相比 CNN baseline 有提升，可以作为改进算法结果。

对应文件：

```text
models/cnn.pth
models/mobilenet_v2.pth
outputs/metrics.csv
outputs/confusion_matrix.png
outputs/model_comparison.png
outputs/cnn_history.json
outputs/mobilenet_v2_history.json
```

## 本地运行方式

在 VS Code 终端运行：

```powershell
cd "E:\Myfolders\02Projects\Coding\traffic-sign-recognition-web"
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

浏览器打开：

```text
http://localhost:8501
```

如果 Streamlit 第一次提示输入 Email，直接按 Enter 跳过。

如果 PowerShell 禁止激活脚本，执行：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

## 项目结构重点

```text
app.py                         Web 页面入口
train.py                       训练脚本
evaluate.py                    评估脚本
requirements.txt               依赖清单
configs/classes.py             GTSRB 43 类标签
src/models.py                  CNN / ResNet18 / MobileNetV2
src/predictor.py               Web 推理封装
src/transforms.py              图像预处理
src/metrics.py                 指标和图表生成
assets/standard_signs/         清晰标准风格图鉴
models/                        训练好的模型权重
outputs/                       指标、混淆矩阵、对比图
docs/                          文档材料
backup_8class_20260628-105612/ 旧 8 类演示版本备份
```

## 为什么会识别错

GTSRB 是德国交通标志数据集，包含 43 类，不包含所有国家和所有交通标志。

如果上传的图片不属于这 43 类，例如“禁止直行”这类 GTSRB 没有的类别，模型只能在已知 43 类里选择最接近的一类，因此会误判。

如果上传的是高清标准图标，也可能因为和 GTSRB 真实道路图片风格不同而出现误判。这属于数据分布差异。

页面中的清晰图鉴只用于帮助用户理解类别；模型训练和评估仍基于 GTSRB 真实道路图片。

## 中期检查要求对照

文档要求：

- baseline 结果
- 系统架构设计图
- 改进算法思路
- CNN baseline 已训练并有测试指标
- 有 `outputs/metrics.csv`
- 有 `outputs/confusion_matrix.png`
- Web 页面能打开
- 页面能展示模型对比表或训练后的指标
- MobileNetV2/ResNet18 改进模型方案已写清楚
- 有架构图和模块说明

当前状态：以上均已满足。

## 结题答辩还需要做

代码和训练已经完成，剩余主要是展示材料：

- 截 3-5 张系统截图
- 做 PPT
- 更新项目报告
- 更新 `docs/minimum_delivery.md` 中过时的“当前项目状态”
- 重新生成队友版压缩包
- 可选：接入 Grad-CAM 热力图
- 可选：补充错误样例分析

## 推荐截图

- Web 页面整体
- 上传 GTSRB 风格图片后的预测结果
- 模型对比表
- 混淆矩阵
- 模型对比柱状图
- 43 类交通标志图鉴

## 给队友运行

不要发送 `.venv/`、`.git/`、`__pycache__/`、`data/raw/`。

需要发送：

```text
app.py
train.py
evaluate.py
requirements.txt
configs/
src/
scripts/
docs/
assets/
models/
outputs/
```

队友解压后按 `docs/setup_windows.md` 安装依赖并运行。

## 后续如果要继续优化

优先级建议：

1. 更新文档和 PPT，而不是继续训练。
2. 增加“错误样例分析”页面或文档。
3. 增加 Grad-CAM 可解释性展示。
4. 如果要面向中国交通标志，需要替换或扩展中国交通标志数据集，不能只靠 GTSRB。

