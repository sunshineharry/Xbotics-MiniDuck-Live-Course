# 先导课 · 仿真环境安装

这门课全程在仿真里进行：小鸭子的身体、舵机和地面都由仿真器计算，训练也在仿真里完成。开课前按下面步骤把环境装好，第一天直播直接上手。每一条命令都可以点右上角一键复制，下方配有对应的实录视频。

<div class="orca-goal-strip">
  <div class="orca-spec-item">
    <strong>开课前完成三件事</strong>
    <ul>
      <li>克隆课程仓库并一行 <code>uv sync</code> 装好全部依赖</li>
      <li>在 JupyterLab 跑通 <code>notebooks/00_prep/01_check.ipynb</code></li>
      <li>在浏览器网页仿真台按 <code>W</code> 让小鸭子走起来</li>
    </ul>
  </div>
  <div class="orca-spec-item">
    <strong>系统与显卡要求</strong>
    <ul>
      <li>Ubuntu 22.04 或 24.04</li>
      <li>NVIDIA 显卡（RTX 20 系及更新）与官方驱动</li>
      <li>约 15 GB 可用硬盘空间</li>
    </ul>
  </div>
</div>

## 1. 一键安装命令

熟悉 Linux 终端的同学，按顺序复制执行下面几条命令即可完成安装；每一步的说明与演示视频见第 2–4 节：

```bash
# 1. 检查显卡，安装 git、编译工具与 ffmpeg（录制仿真画面）
nvidia-smi
sudo apt update && sudo apt install -y git build-essential ffmpeg

# 2. 安装 uv 并载入当前终端环境
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"

# 3. 下载课程代码并一键安装 Python 3.12 与全部依赖（首次约 8 GB）
git clone https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course.git
cd Xbotics-MiniDuck-Live-Course
uv sync

# 4. 启动 JupyterLab，打开 notebooks/00_prep/01_check.ipynb 逐格运行
uv run jupyter lab
```

## 2. 分步安装

### 2.1 下载课程代码

```bash
git clone https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course.git
cd Xbotics-MiniDuck-Live-Course
```

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-clone.jpg">
    <source src="_static/media/prep-clone.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">克隆课程仓库并进入目录。</div>
</div>

代码按单向依赖分成三个 Python 包（`deploy` → `training` → `miniduck_sim`），全部动手 notebook 收在 `notebooks/` 下并按上课顺序编号：

```text
Xbotics-MiniDuck-Live-Course/
├── notebooks/      课程全部动手代码（按上课顺序编号）
│   ├── 00_prep/        先导课：01_check.ipynb
│   ├── 01_day1/        第一天：01_env.ipynb
│   ├── 02_day2/        第二天：01_train.ipynb
│   └── 03_day3/        第三天：01_reward.ipynb
├── miniduck_sim/   仿真环境（DuckEnv）、各动作奖励（tasks/）、19 项随机化与机器人模型
├── training/       PPO（TorchRL + Lightning）、训练入口 train.py 与批量评测 evaluate.py
├── deploy/         策略导出（.onnx / .json）与仿真查看器
├── policies/       出厂默认策略
├── checkpoints/    第三天续训用的走路起点权重（walk.ckpt）
└── web_sim/        浏览器实时仿真台
```

### 2.2 检查显卡

确认系统识别到 NVIDIA 显卡和驱动（显卡型号以你的机器为准）：

```bash
nvidia-smi
```

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-gpu.jpg">
    <source src="_static/media/prep-gpu.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">能打出显卡型号和驱动版本，说明驱动已经就绪。</div>
</div>

### 2.3 检查 C 编译器与 ffmpeg

评测录像需要 `ffmpeg`；如果提示找不到，先安装 `build-essential` 与 `ffmpeg`：

```bash
gcc --version && ffmpeg -version | head -n 1
# 若提示找不到，执行下面一行安装：
sudo apt update && sudo apt install -y git build-essential ffmpeg
```

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-gcc.jpg">
    <source src="_static/media/prep-gcc.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">打印出 gcc 版本号即可。</div>
</div>

### 2.4 安装 uv

课程用 `uv` 统一管理 Python 3.12、PyTorch、TorchRL、PyTorch Lightning、MuJoCo 与 JupyterLab：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"
command -v uv
```

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-uv.jpg">
    <source src="_static/media/prep-uv.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">最后一行打出 uv 路径，说明当前终端已经找得到它。</div>
</div>

### 2.5 安装依赖

在课程目录里运行：

```bash
uv sync
```

第一次运行会自动下载 Python 3.12、PyTorch、TorchRL、Lightning、CUDA 库、MuJoCo 仿真引擎和 JupyterLab，装完约 8 GB，用时取决于网速。

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-sync.jpg">
    <source src="_static/media/prep-sync.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">uv sync 一键装好全部依赖（等待过程已快进）。</div>
</div>

## 3. 检查环境

### 3.1 启动 JupyterLab

仍在课程目录里运行：

```bash
uv run jupyter lab
```

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-lab.jpg">
    <source src="_static/media/prep-lab.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">运行后浏览器自动打开 JupyterLab，也可手动打开终端打印的地址。</div>
</div>

### 3.2 运行环境检查 Notebook

在左侧文件栏依次点开 `notebooks` → `00_prep` → `01_check.ipynb`，从第一格开始按 `Shift + Enter` 一格一格运行：

::::{container} duck-check-table
| 代码格 | 预期输出 | 说明 |
| --- | --- | --- |
| 第一格 `torch.cuda.is_available()` | `True` | PyTorch 已经用上 NVIDIA 显卡 |
| 第二格 `torch.cuda.get_device_name(0)` | 显卡型号 | 以你自己的机器为准 |
| 第三格 `DuckEnv("walk", num_envs=4, seed=1).reset()` | `{'observation': torch.Size([4, 61]), 'critic_observation': torch.Size([4, 76])}` | 4 台并行小鸭子，策略观测 61 维、价值网络观测 76 维；首次运行需编译仿真核，会多等十几秒 |
::::

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-check.jpg">
    <source src="_static/media/prep-check.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">三格都得到正常输出，说明显卡与仿真环境已经装好。</div>
</div>

## 4. 本机网页仿真台

### 4.1 启动服务

回到终端，在课程目录运行：

```bash
uv run python web_sim/scripts/serve.py
```

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-serve.jpg">
    <source src="_static/media/prep-serve.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">终端打印出 http://127.0.0.1:4173 后，用浏览器打开。</div>
</div>

### 4.2 按 W 让小鸭子走起来

页面载入后小鸭子自动站稳，按住 **`W`** 键它就会往前走；右侧示波器实时显示角速度、重力投影、速度跟踪、关节角度和 61 维观测。第三天把自己训好的策略导出成 `.onnx` 与 `.json` 后，一起拖进这个页面就能试跑。

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-walk.jpg">
    <source src="_static/media/prep-walk.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">看到小鸭子站稳并按 W 走起来，先导课环境准备就全部完成了。</div>
</div>

## 5. 在线网页仿真台

浏览器直接打开在线版即可运行同一套 MuJoCo 物理引擎与 6 个出厂策略，免安装：

<div class="orca-actions">
  <a class="orca-btn orca-btn-primary" href="web-sim/index.html" target="_blank" rel="noopener">打开在线网页仿真台</a>
</div>

| 按键 | 作用 |
| --- | --- |
| `W` / `S` / `A` / `D` | 前进、后退、左右平移 |
| `Q` / `E` | 左右转向 |
| 方向键 | 转动头部 |
| `J` / `K` | 坐下、起立 |
| `1` / `2` / `3` | 捡东西、踢球、前滚翻 |
| `M` / `R` | 张嘴、站立复位 |
| `Shift` + 鼠标左键拖动机身 | 推倒测试抗扰与自动起身 |

<div class="orca-video-natural">
  <video controls muted loop playsinline preload="metadata" poster="_static/media/prep-online.jpg">
    <source src="_static/media/prep-online.mp4" type="video/mp4">
  </video>
  <div class="orca-video-cap">在线网页仿真台：按住 Shift 拖动机身推一下，小鸭子自己恢复站稳。</div>
</div>

## 6. 算力自由云主机操作

> **国内网络加速提示**：如果 `git clone` 或 `uv sync` 下载 GitHub 依赖较慢，可先执行：
> ```bash
> git config --global url."https://gh-proxy.com/https://github.com/".insteadOf "https://github.com/"
> ```


使用 [算力自由](https://www.gpufree.cn/) 租用云端 GPU 实例的同学，按下面四步把课程环境装在数据盘并接入平台自带的 JupyterLab。

### 6.1 租用实例

1. 登录 [算力自由](https://www.gpufree.cn/) 创建实例，显卡推荐选 **RTX 4090（24 GB）**。
2. 镜像选择 **PyTorch 2.7 · CUDA 12.8 · Python 3.12**。
3. 实例开机后，在控制台点击 **JupyterLab** 进入工作台，新建一个 **Terminal**（或通过页面提供的 SSH 命令登录）。

### 6.2 在数据盘安装课程环境

算力自由的系统盘容量较小（30 GB），把代码、虚拟环境和 `uv` 缓存放在数据盘 `/root/gpufree-data`，再软链到 `/root/`，平台自带 JupyterLab 的左侧根目录就能直接点开课程文件夹。在终端依次执行：

```bash
# 1. 在数据盘克隆课程仓库，并软链到 /root 方便自带 JupyterLab 直接访问
cd /root/gpufree-data
git clone https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course.git
ln -sfn /root/gpufree-data/Xbotics-MiniDuck-Live-Course /root/Xbotics-MiniDuck-Live-Course
cd /root/Xbotics-MiniDuck-Live-Course

# 2. 安装无头渲染库、编译工具与 ffmpeg，并将 /usr/local/lib/libcuda.so 指向真实驱动（避免 Warp 报 CUDA error 34）
apt-get update && apt-get install -y --no-install-recommends \
  build-essential ffmpeg libegl1 libgl1 libgles2 libglvnd0 libosmesa6 libglfw3
ln -sfn /usr/lib/x86_64-linux-gnu/libcuda.so.1 /usr/local/lib/libcuda.so
ldconfig

# 3. 安装 uv，把缓存放在数据盘并同步课程依赖
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"
export UV_DEFAULT_INDEX=https://mirrors.cloud.tencent.com/pypi/simple
export UV_CACHE_DIR=/root/gpufree-data/.cache/uv
export UV_PYTHON=/usr/bin/python3.12
export UV_PYTHON_DOWNLOADS=never
uv sync --python /usr/bin/python3.12
```

### 6.3 接入平台自带 JupyterLab

把刚装好的课程环境注册为自带 JupyterLab 的内核，并写入无头渲染与 CUDA 环境变量：

```bash
cd /root/Xbotics-MiniDuck-Live-Course
.venv/bin/python -m ipykernel install --user \
  --name miniduck-live --display-name "MiniDuck Live (Python 3.12)"

.venv/bin/python - <<'PY'
import json
from pathlib import Path
p = Path.home() / ".local/share/jupyter/kernels/miniduck-live/kernel.json"
d = json.loads(p.read_text())
d.setdefault("env", {}).update({
    "MUJOCO_GL": "egl",
    "WANDB_MODE": "offline",
    "LD_LIBRARY_PATH": "/usr/lib/x86_64-linux-gnu:/usr/local/cuda/lib64",
})
p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
PY

grep -q "Xbotics-MiniDuck-Live-Course" /root/.bashrc || cat >> /root/.bashrc <<'EOF'
# Xbotics-MiniDuck-Live-Course
export PATH="$HOME/.local/bin:$PATH"
export UV_DEFAULT_INDEX=https://mirrors.cloud.tencent.com/pypi/simple
export UV_CACHE_DIR=/root/gpufree-data/.cache/uv
export UV_PYTHON=/usr/bin/python3.12
export UV_PYTHON_DOWNLOADS=never
export MUJOCO_GL=egl
export WANDB_MODE=offline
EOF
```

### 6.4 验证运行与关机说明

1. 刷新平台自带的 **JupyterLab** 页面，左侧依次点开 `Xbotics-MiniDuck-Live-Course` → `notebooks` → `00_prep` → `01_check.ipynb`。
2. 在 notebook 右上角将内核切换为 **`MiniDuck Live (Python 3.12)`**，按 `Shift + Enter` 逐格运行，三格分别输出 `True`、显卡型号与 `{'observation': torch.Size([4, 61]), 'critic_observation': torch.Size([4, 76])}` 即安装完成。
3. 网页仿真台直接在自己电脑浏览器打开 <a href="web-sim/index.html" target="_blank" rel="noopener">在线网页仿真台</a> 即可，无需在云主机上转发端口。

<div class="orca-note">
  <p><strong>计费与数据保留：</strong>不用时在算力自由控制台点击<strong>关机</strong>即可停止计费，数据盘 <code>/root/gpufree-data</code> 里的代码与环境会保留；<strong>不要点击释放实例</strong>，释放会清空数据盘。</p>
</div>

## 7. 常见问题

:::{dropdown} 第三格运行 `DuckEnv("walk", num_envs=4, seed=1).reset()` 卡住很久没有立刻输出
- **原因**：首次运行需要为当前显卡编译 MuJoCo Warp 仿真核，一般需要几十秒到一分钟；编译结果会自动缓存，之后再跑只需几秒。
- **处理**：耐心等待第一遍编译完成即可，不要中断内核。
:::

:::{dropdown} 提示 `command not found: uv`
- **原因**：刚装完 `uv` 后当前终端还没有重新读环境变量。
- **处理**：执行 `source "$HOME/.local/bin/env"`，或重开一个终端窗口后再跑 `uv sync`。
:::
