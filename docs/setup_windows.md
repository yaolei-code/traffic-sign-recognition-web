# Windows 运行说明

## 1. 安装 Python

推荐安装 Python 3.10 或 Python 3.11。安装时勾选：

```text
Add python.exe to PATH
```

如果电脑已经有旧版 Python，不要直接覆盖旧项目环境。给本项目单独创建虚拟环境即可。

## 2. 创建虚拟环境

在项目根目录打开 PowerShell：

```powershell
cd "traffic-sign-recognition-web"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
```

确认版本是 Python 3.10 或更新。

## 3. 安装依赖

```powershell
pip install -r requirements.txt
```

如果 PyTorch 下载很慢，可以先只在一台答辩电脑上配好环境和模型，其他队友主要负责阅读代码、文档和答辩内容。

## 4. 检查环境

```powershell
python scripts/check_env.py
```

如果显示依赖缺失，重新执行：

```powershell
pip install -r requirements.txt
```

## 5. 训练 baseline

快速调试可以先训练部分类别：

```powershell
python train.py --model cnn --epochs 2 --class-ids 0,1,2,14,17,33,34,35
```

完整训练可以运行：

```powershell
python train.py --model cnn --epochs 5
python train.py --model mobilenet_v2 --epochs 5 --lr 0.0003
```

## 6. 启动 Web 系统

```powershell
streamlit run app.py
```

页面打开后，上传交通标志图片，选择模型，查看预测类别和置信度。

## 7. 发给队友时不要包含的目录

这些目录和文件不建议发给队友或上传 GitHub：

```text
.venv/
__pycache__/
data/raw/
data/processed/
```

训练好的模型文件可以单独发：

```text
models/cnn.pth
models/mobilenet_v2.pth
models/resnet18.pth
```
