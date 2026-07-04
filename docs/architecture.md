# 系统架构设计图

## 整体架构（Mermaid 流程图）

```mermaid
flowchart TB
    subgraph 数据层["📦 数据层"]
        A["GTSRB 数据集
        43 类交通标志
        5 万+ 标注图片"]
        B["torchvision.datasets
        自动下载 + 预处理"]
    end

    subgraph 训练层["🏋 训练层"]
        C["✅ CNN Baseline
        自建三层卷积网络
        参数量 ~1.2M"]
        D["✅ MobileNetV2 改进模型
        ImageNet 预训练
        迁移学习微调"]
        B --> C
        B --> D
    end

    subgraph 评估层["📊 评估层"]
        E["evaluate.py
        指标计算 + 可视化"]
        C --> E
        D --> E
        E --> F["metrics.csv
        准确率 94.5% → 95.4%"]
        E --> G["confusion_matrix.png
        混淆矩阵"]
        E --> H["model_comparison.png
        模型对比图"]
    end

    subgraph 推理层["🔮 推理层"]
        I["src/predictor.py
        模型加载 + 推理"]
        D --> I
        C --> I
    end

    subgraph 展示层["🌐 展示层 (Streamlit)"]
        J["用户上传图片"]
        K["或选择测试样例
        43 张内置图片"]
        L["预测结果展示
        Top-3 类别 + 置信度"]
        M["模型对比面板
        指标表 + 对比图"]
        N["交通标志图鉴
        43 类标准标志展示"]
    end

    J --> I
    K --> I
    I --> L
    F --> M
    G --> M
    H --> M
    I --> N

    style C fill:#a8d5ff
    style D fill:#4caf50,color:#fff
    style L fill:#ffeb3b
    style F fill:#ff9800,color:#fff
```

## 数据流说明

1. **输入**：用户上传交通标志图片（或从内置 43 张测试样例中选择）
2. **预处理**：图像缩放至 64×64、Tensor 转换、归一化
3. **推理**：加载 CNN 或 MobileNetV2 模型权重，前向传播计算
4. **输出**：Top-3 预测类别 + 置信度 + 中文名称
5. **对比**：右侧面板展示 CNN baseline vs MobileNetV2 的指标对比

## 模块划分

| 模块 | 文件 | 职责 |
|------|------|------|
| 数据处理 | `src/data.py`、`src/transforms.py` | 数据加载、增强、预处理 |
| 模型定义 | `src/models.py` | CNN、ResNet18、MobileNetV2 模型工厂 |
| 训练 | `train.py` | 命令行训练，支持多模型 |
| 评估 | `evaluate.py`、`src/metrics.py` | 指标计算、混淆矩阵、对比图 |
| 推理 | `src/predictor.py` | 模型加载、单图推理、Top-K 预测 |
| 可视化 | `src/gradcam.py` | Grad-CAM 热力图（可选） |
| Web 界面 | `app.py` | Streamlit 全功能页面 |
| 图鉴 | `scripts/download_gallery.py` | 自动下载标准标志图 |
