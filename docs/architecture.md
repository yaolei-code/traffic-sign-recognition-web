# 系统架构

```mermaid
flowchart LR
    A["GTSRB traffic sign images"] --> B["Data preprocessing"]
    B --> C1["CNN baseline training"]
    B --> C2["ResNet18 / MobileNetV2 fine-tuning"]
    C1 --> D["Evaluation metrics"]
    C2 --> D
    D --> E["Metrics table and charts"]
    C1 --> F["Saved model weights"]
    C2 --> F
    F --> G["Streamlit Web app"]
    H["Uploaded image"] --> G
    G --> I["Top-3 prediction and confidence"]
    G --> J["Model comparison display"]
```

## 数据流

1. 用户上传交通标志图片。
2. Web 系统执行图像缩放、Tensor 转换和归一化。
3. 用户选择 CNN、ResNet18 或 MobileNetV2。
4. 系统加载对应模型权重并输出预测结果。
5. 页面展示 Top-3 类别、置信度和模型对比图。
