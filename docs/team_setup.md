# 队友复现与环境说明

这份说明用于把项目交给队友、老师或另一台电脑时复现运行环境。

## 结论

- 不要使用 Python 3.6 运行本项目。
- 不需要覆盖电脑上的旧 Python。
- 推荐给本项目单独安装 Python 3.10 或 Python 3.11，并创建独立虚拟环境 `.venv`。
- 队友电脑只需要按本文档创建环境、安装依赖、放入模型权重，就能启动 Web 演示。

## 为什么不能用旧 Python

当前项目依赖 PyTorch、TorchVision、Streamlit、Pandas、Scikit-learn 等库，Python 3.6 已经太旧，很多依赖无法安装或无法正常运行。

项目代码也使用了 Python 3.10 语法，例如：

```python
str | Path
list[int]
```

因此推荐统一使用 Python 3.10 或 Python 3.11。

## 不影响其他实验的做法

如果电脑里已经有旧 Python，不要卸载，也不要覆盖。安装新版 Python 时使用并存方式：

1. 安装 Python 3.10 或 3.11。
2. 只在本项目目录创建 `.venv`。
3. 每次运行本项目时先激活 `.venv`。
4. 其他实验继续使用它们原来的 Python。

Windows 上可以用 `py` 启动指定版本：

```powershell
py -0p
py -3.10 --version
py -3.10 -m venv .venv
```

如果没有 `py -3.10`，说明还没安装 Python 3.10。

安装新版 Python 时，可以保留旧 Python。为了减少对其他实验的影响，优先使用 `py -3.10` 或 `py -3.11` 创建本项目虚拟环境，而不是依赖全局 `python` 指向哪个版本。

## 新电脑快速配置

在项目根目录打开 PowerShell：

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python scripts/check_env.py
```

如果电脑没有 `py -3.10`，也可以安装 Python 3.11 后运行：

```powershell
py -3.11 -m venv .venv
```

## 一键脚本

项目提供了 Windows 脚本：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\bootstrap_windows.ps1
```

脚本会：

- 检查是否存在 Python 3.10 或 3.11。
- 创建 `.venv`。
- 安装 `requirements.txt`。
- 运行 `scripts/check_env.py`。

## 发给队友时需要包含什么

建议包含：

```text
app.py
train.py
evaluate.py
configs/
docs/
scripts/
src/
README.md
requirements.txt
```

如果要让队友直接演示预测，还需要单独提供训练好的模型权重：

```text
models/cnn.pth
models/mobilenet_v2.pth
```

如果要让队友重新训练，还需要让脚本自动下载 GTSRB 数据集，或单独提供 `data/raw/`。

## 不建议直接发送的内容

这些内容通常很大或和本机环境绑定，不建议发给队友：

```text
.venv/
__pycache__/
.idea/
data/raw/
outputs/
```

模型权重和输出图表可以作为答辩材料单独发送。

## 队友最小运行流程

如果只是演示 Web 系统：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\bootstrap_windows.ps1
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

如果要重新训练 baseline：

```powershell
.\.venv\Scripts\Activate.ps1
python train.py --model cnn --epochs 2 --class-ids 0,1,2,14,17,33,34,35
streamlit run app.py
```
