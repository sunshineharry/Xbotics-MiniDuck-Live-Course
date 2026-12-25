# 小鸭子 MiniDuck 强化学习直播课

MiniDuck 是一台高约 25 厘米、重约 0.79 千克的双足机器人，行走、起身和翻滚都由神经网络控制。
这门课用它的仿真讲强化学习：一节先导课装好环境，三天直播从强化学习的基本问题讲到 PPO，再到配置奖励与随机化、继续训练、评测，并把自己的策略导出到浏览器的仿真台里运行。

- **课程网站（先导课教程与三天课件）**：https://sunshineharry.github.io/Xbotics-MiniDuck-Live-Course/
- **在线网页仿真台（免安装）**：https://sunshineharry.github.io/Xbotics-MiniDuck-Live-Course/web-sim/

## 课程动手代码

按顺序打开 `notebooks/` 里的四本 notebook：

| 顺序 | notebook | 内容 | 显存与用时（RTX 3080 Ti） |
| --- | --- | --- | --- |
| 先导课 | [`00_prep/01_check.ipynb`](notebooks/00_prep/01_check.ipynb) | 检查显卡与仿真环境 | 约 1 GB |
| 第一天 | [`01_day1/01_env.ipynb`](notebooks/01_day1/01_env.ipynb) | 让小鸭子做随机动作，查看观测、奖励、回合与回报 | 约 1 GB |
| 第二天 | [`02_day2/01_train.ipynb`](notebooks/02_day2/01_train.ipynb) | 用 TorchRL 与 Lightning 完成一次 PPO 训练，比较训练前后的行走 | 约 6 GB，训练 300 轮约 12 分钟 |
| 第三天 | [`03_day3/01_reward.ipynb`](notebooks/03_day3/01_reward.ipynb) | 奖励与随机化配置、续训、评测与导出试跑 | 约 6 GB，训练 300 轮约 12 分钟 |

## 安装环境

需要一台带 NVIDIA 显卡（RTX 20 系及更新）的电脑或云主机，系统为 Ubuntu 22.04 或 24.04，约 15 GB 可用磁盘空间。

```bash
# 1. 安装系统软件：git 下载代码，build-essential 提供编译工具，ffmpeg 用于录制和播放仿真画面
sudo apt update && sudo apt install -y git build-essential ffmpeg

# 2. 安装 uv（Python 环境管理工具），并在当前终端启用
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"

# 3. 下载课程代码，安装全部依赖
git clone https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course.git
cd Xbotics-MiniDuck-Live-Course
uv sync

# 4. 打开 JupyterLab，运行 notebooks/00_prep/01_check.ipynb
uv run jupyter lab
```

## 训练自己的策略

训练一个走路策略，核心代码是这四行：

```python
env = DuckEnv("walk", num_envs=2048, seed=1)
model = PPOModule()
data = RolloutData(env, model)
L.Trainer(max_epochs=6000, reload_dataloaders_every_n_epochs=1).fit(model, data)
```

`PPOModule` 与 `RolloutData` 写在 [`training/ppo.py`](training/ppo.py) 中，强化学习组件来自 TorchRL：`TensorDict` 按名称存取数据，`ProbabilisticActor` 采样动作，`ValueOperator` 估计状态价值，`ClipPPOLoss` 计算损失，`generalized_advantage_estimate` 估计优势。
训练循环由 PyTorch Lightning 管理：取数据、计算损失、反向传播、更新参数，都在 `fit` 中完成。

命令行训练在此基础上加入随机化范围由小到大、自动调整学习率、左右对称约束、定期评测与存盘。在仓库根目录执行：

```bash
source .envrc                                                                  # 录像渲染与日志的设置

uv run python -m training.train walk --out runs/walk --num-envs 2048           # 从零训练 6000 轮，RTX 3080 Ti 约 4 小时
uv run python -m training.train walk --out runs/walk --num-envs 2048 --resume  # 中断后继续

uv run python -m training.evaluate walk --checkpoint runs/walk/last.ckpt --out runs/walk/exam    # 用 256 台机器人批量评测，与出厂策略比较，并录像
uv run python -m deploy.export walk --checkpoint runs/walk/last.ckpt --out runs/walk/2026-11-26-hd1910/velstand-slope    # 导出 .onnx 与 .json
```

显存 16 GB 以上时可以去掉 `--num-envs 2048`，默认并行 4096 台，约占 11 GB；显存 8 GB 时改成 1024。
训练其他动作只需更换名称：`standup`（站立与起身）、`sitstand`（坐下与起立）、`ground_pick`（捡东西）、`ball_kick`（踢球）、`roulade`（前滚翻）。

要修改奖励，编辑 [`miniduck_sim/tasks/walk.py`](miniduck_sim/tasks/walk.py) 的 `WEIGHTS`；要修改随机化范围，编辑 [`miniduck_sim/randomization.py`](miniduck_sim/randomization.py) 的 `RANGES`。

## 网页仿真台

在本机启动，物理计算和策略推理都在浏览器里完成：

```bash
uv run python web_sim/scripts/serve.py
```

用浏览器打开 <http://127.0.0.1:4173/>，按住 W 向前走，Q、E 转向，1、2、3 分别是捡东西、踢球、前滚翻。
把导出的 `velstand_slope.onnx` 与 `velstand-flat.json` 一起拖进页面，就能看到自己训练的策略怎样走路。操作说明见 [`web_sim/README.md`](web_sim/README.md)。

## 仓库目录

代码分为三个 Python 包，依赖关系是单向的：`deploy` → `training` → `miniduck_sim`。

```text
├── notebooks/       课程动手代码：00_prep → 01_day1 → 02_day2 → 03_day3
├── miniduck_sim/    仿真，对外只有环境 DuckEnv；动作在 tasks/，随机化在 randomization.py，机器人模型在 model/
├── training/        PPO（ppo.py）、训练入口 train.py、评测入口 evaluate.py
├── deploy/          把策略导出成网页仿真台使用的文件
├── checkpoints/     walk.ckpt，训练了 6000 轮的走路权重，第三天继续训练的起点
├── policies/        出厂策略：.onnx 与运行配置
└── web_sim/         网页仿真台
```

各模块的分工见 [ARCHITECTURE.md](ARCHITECTURE.md)，版本信息见 [versions.toml](versions.toml)。
代码以 Apache-2.0 授权（[LICENSE](LICENSE)），机器人网格为 CC BY-NC-SA 4.0，不得商用（[LICENSE-MODELS.md](LICENSE-MODELS.md)）。
