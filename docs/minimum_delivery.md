# 最小交付标准

这份清单用于判断项目是否已经达到小学期“能交、能中期检查、能答辩演示”的最低要求。

## A. 开题阶段最低标准

- 明确题目：基于深度学习的交通标志识别与模型对比系统
- 明确应用场景：辅助驾驶、道路安全、智能交通
- 明确智能问题：交通标志图像分类
- 明确 baseline：Simple CNN
- 明确改进方法：ResNet18 或 MobileNetV2 迁移学习
- 明确系统模块：数据处理、训练、评估、Web 推理、可视化
- 有系统架构图：[architecture.md](architecture.md)
- 有分工建议：[project_plan.md](project_plan.md)

达到以上内容，就能支撑 6月30日开题表。

## B. 中期检查最低标准

老师要求中期检查提交 baseline 结果、系统架构设计图、改进算法思路。

最低可交内容：

- CNN baseline 已训练，得到一组测试指标
- 至少有 `outputs/metrics.csv`
- 至少有 `outputs/confusion_matrix.png`
- Web 页面能打开
- 页面能展示模型对比表或训练后的指标
- MobileNetV2/ResNet18 改进模型方案已写清楚
- 有架构图和模块说明

如果时间很紧，可以先使用 8-10 个类别的小子集训练，保证能演示。

## C. 结题答辩最低标准

老师最终看完成度、改进算法、展示性、实用性、创新性、工作量。

最低可交内容：

- Web 系统可以上传图片并输出预测结果
- 至少有两个模型：
  - CNN baseline
  - MobileNetV2 或 ResNet18 改进模型
- 有模型指标对比：
  - Accuracy
  - Precision
  - Recall
  - F1
- 有混淆矩阵
- 有模型对比图
- 有至少 3-5 张系统截图
- 有 PPT：
  - 背景与需求
  - 数据集介绍
  - Baseline
  - 改进模型
  - 系统架构
  - 实验结果
  - 演示流程
  - 总结与展望
- 每个成员能讲清楚自己负责的部分

## D. 加分但非必须

- Grad-CAM 热力图
- 错误样例分析
- 推理时间对比
- 模型大小对比
- 完整 43 类训练
- 更漂亮的 Web 页面

## E. 当前项目状态

截至当前版本：

- 已完成项目文件夹与 Git 初始化
- 已完成 Streamlit 中文 Web 页面
- 已完成 CNN、ResNet18、MobileNetV2 模型代码
- 已完成训练脚本和评估脚本
- 已完成指标表、混淆矩阵、模型对比图生成逻辑
- 已完成项目计划、架构图、答辩问答卡
- 已完成 Windows 运行说明和环境检查脚本
- 已完成 GTSRB 数据集下载与预处理
- 已完成完整 43 类 CNN baseline 训练
- 已完成完整 43 类 MobileNetV2 改进模型训练
- 已生成真实模型权重：
  - `models/cnn.pth`
  - `models/mobilenet_v2.pth`
- 已生成真实实验结果：
  - `outputs/metrics.csv`
  - `outputs/confusion_matrix.png`
  - `outputs/model_comparison.png`
- 已完成 Web 端真实预测演示
- 已完成 43 类交通标志清晰图鉴
- 已完成队友运行说明和继续开发上下文文档

当前 43 类训练结果：

| 模型 | Accuracy | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| CNN baseline | 94.51% | 93.60% | 92.63% | 92.63% |
| MobileNetV2 | 95.40% | 93.49% | 93.85% | 93.42% |

当前结论：

- 项目已经满足开题、中期检查和结题答辩的最低可交付要求。
- MobileNetV2 相比 CNN baseline 有指标提升，可作为改进算法效果说明。
- 完整 43 类训练、中文 Web 页面和清晰类别图鉴属于展示完整度提升。

还没完成：

- 截取 3-5 张系统截图
- 制作结题答辩 PPT
- 整理实习报告
- 根据实际成员情况确认分工说明
- 可选：补充 Grad-CAM 热力图
- 可选：补充错误样例分析
