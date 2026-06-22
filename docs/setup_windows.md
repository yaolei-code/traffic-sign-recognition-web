# Windows 运行说明（队友版）

> 无论你的电脑上已经有什么版本的 Python，本项目的虚拟环境都是隔离的，不会影响你其他实验的环境。

## 0. 快速自检

打开 PowerShell 或终端，输入 `python --version`。如果显示的是 **Python 3.6.x**，说明默认 Python 太老，需要先安装新版 Python（见第 1 步）。

---

## 1. 安装 Python 3.10+

如果你的电脑已经有 Python 3.10 或更新版本，跳到第 2 步。

如果只有 Python 3.6 等老版本：**不要卸载旧版本**（其他实验可能依赖它）。

推荐方式：
- 从 [python.org](https://www.python.org/downloads/) 下载 Python 3.10+ 安装包
- 安装时勾选 `Add Python to PATH`
- 或者用 Scoop：`scoop install python`（如果你装了 Scoop）

安装完成后，重新打开终端，确认新版 Python 可用。

---

## 2. 创建虚拟环境

在项目根目录打开终端（PowerShell 推荐）：

```powershell
cd traffic-sign-recognition-web
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version          # 应显示 Python 3.10 或更新
```

> 如果 `Activate.ps1` 报权限错误，先执行：`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

---

## 3. 安装依赖

> ⚠️ **安装前请断开 VPN/代理**，否则 PyTorch 可能下载失败。

如果下载慢，使用清华镜像源：

```powershell
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
```

网络快的同学可以直接：

```powershell
pip install -r requirements.txt
```

安装完成后验证：

```powershell
python scripts/check_env.py
```

应该显示所有包都是 `OK`。

---

## 4. 获取模型权重

训练好的模型文件比较大（~18MB），不在 Git 仓库里。两种方式获取：

**方式一：让训好模型的人发给你**
```
models/cnn.pth           (8.5 MB)
models/mobilenet_v2.pth  (9.0 MB)
```
放到项目 `models/` 目录下即可。

**方式二：自己训练**

子集训练（快，10 分钟）：
```powershell
python train.py --model cnn --epochs 5 --class-ids 0,1,2,14,17,33,34,35
python train.py --model mobilenet_v2 --epochs 5 --lr 0.0003 --class-ids 0,1,2,14,17,33,34,35
```

完整 43 类训练（慢，数小时）：
```powershell
python train.py --model cnn --epochs 5
python train.py --model mobilenet_v2 --epochs 5 --lr 0.0003
```

> 首次运行会自动下载 GTSRB 数据集到 `data/raw/`。

---

## 5. 启动 Web 系统

```powershell
streamlit run app.py
```

浏览器打开 `http://localhost:8501`，上传交通标志图片，选择模型，即可看到预测结果。

> 首次启动 Streamlit 会询问邮箱，直接回车跳过即可。

---

## 6. 不要发给队友的文件

这些目录/文件已在 `.gitignore` 中排除：

```text
.venv/          # 虚拟环境，队友自己创建
data/           # GTSRB 数据集，训练时自动下载
models/         # 模型权重，单独传输
outputs/        # 生成的图表，自己训练后产生
__pycache__/    # Python 缓存
```

---

## 7. 常见问题

| 问题 | 解决 |
|------|------|
| pip 下 PyTorch 超时 | 断开 VPN，换清华源 |
| `python --version` 显示 3.6 | 用完整路径指定新版 Python，或装 Scoop 管理多版本 |
| 虚拟环境激活失败 | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| 没有模型权重文件 | 找已训练的同学要，或自己跑 `train.py` |
| Web 页面打不开 | 确认 `streamlit run app.py` 没有报错，浏览器访问 `localhost:8501` |
