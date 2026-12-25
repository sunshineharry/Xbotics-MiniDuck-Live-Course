# 架构

三个 Python 包，依赖只往下走，由 `lint-imports` 逐条核对（规则写在 `pyproject.toml`）：

```
deploy/          导出策略并核对，在仿真中查看策略
   │
training/        训练算法、训练入口、评测入口
   │
miniduck_sim/    仿真，对外只有 DuckEnv 与动作名称表 SKILLS
```

训练代码不接触模拟器，只使用 `DuckEnv`；七个动作互不 import。

## 一步（20 毫秒）里发生什么

```
策略给出 14 个动作
  → handover.py       这一步由哪份策略控制；由其他策略控制时，换成那份策略的动作
  → servo.py Board    加站姿 → 低通 → 限制在关节行程内 → 取整到舵机刻度
  → 4 个物理步，每步 5 毫秒：
        servo.py HD1910   通信延迟 → 位置环与直流电机 → 摩擦 → 力矩
        MuJoCo            接触、齿隙、重力（斜坡通过倾斜重力方向实现）
  → tasks/<动作>.py   计算奖励与终止；摔倒或到达时长的机器人当场开始新回合
        randomization.py  新回合更换一台参数不同的机器人与一块不同的地面
        ground.py         初始姿势与地面重叠时，抬高到刚好接触
  → sensors.py        真值 → 延迟 → 零位误差 → 按刻度取整 → 噪声
  → 策略看到的 61 个数
```

`DuckEnv.step` 返回的 `info["mine"]` 说明这一步是否由正在训练的策略控制；不是的话，动作不由它产生，数据只用于训练价值网络。

## 仿真 `miniduck_sim/`

| 文件 | 内容 |
| --- | --- |
| `env.py` | `DuckEnv`：Gymnasium 的 `VectorEnv` 接口；把一个动作配成完整的环境；观测的组成 |
| `randomization.py` | 每个回合采样一次的 19 项参数（`RANGES`）与每次读数的 4 项噪声（`NOISE`），七个动作共用 |
| `sensors.py` | 34 个传感器读数的计算 |
| `servo.py` | 控制板的下发（`Board`）与 HD-1910 舵机（`HD1910`，BAM 的 M6 模型） |
| `ground.py` | 斜坡、初始姿势的放置、头部离地高度 |
| `handover.py` | 与其他策略的切换；读取出厂策略的 ONNX；固件下发动作的规则 |
| `mirror.py` | 左右镜像：观测、动作、参考动作的对应变换 |
| `motions.py` | 参考动作库、可微正运动学、跟踪奖励 |
| `tasks/<动作>.py` | 一个动作一个文件：`WEIGHTS` 奖励权重、`TERMS` 计算方法、`RAMPS` 随训练变化的权重、初始状态、指令、评测时成功的条件 |
| `model/` | 机器人模型、舵机参数、硬件配置，来源见其中的 README |

任务的通用奖励函数来自上游 `mjlab_microduck`（代码里写作 `duck`）与 `mjlab`，仿真器是 MuJoCo Warp。

## 训练 `training/`

| 文件 | 内容 |
| --- | --- |
| `ppo.py` | `RolloutData` 采集数据、计算优势、划分小批；`PPOModule` 两个网络与损失。组件来自 TorchRL，循环交给 Lightning |
| `callbacks.py` | 随机化范围由小到大、按 KL 散度调整学习率、后期减小探索、左右对称、定期评测、记录日志 |
| `train.py` | 命令行训练入口；每个动作的训练轮数与附加功能写在 `RECIPES` |
| `evaluate.py` | 批量评测、与出厂策略逐台比较、录像与缩略图 |
| `supermimic.py` | 跟踪参考动作的训练算法，课程不使用 |

一轮（Lightning 的一个 epoch）：每台机器人运行 24 步，数据切成 4 个小批、重复使用 5 遍。
奖励权重、坡度与推力按 `env.round`（每台运行过的步数 ÷ 24）由易到难，它随权重一起存盘。

**评测**：`DuckEnv(动作, seed=7, exam=True)`，难度最高，256 台机器人的参数由固定种子生成，两份策略可以逐台比较。
站立评测两个场景：各种初始情形各一次；全部仰躺在光滑的地面上。

## 导出 `deploy/`

| 文件 | 内容 |
| --- | --- |
| `export.py` | `.ckpt` → ONNX、运行配置、清单，并核对 |
| `policy_config.py` | 网页仿真台的运行配置 `<名称>.json` |
| `viewer.py` | 查看一份策略的运行效果：`.ckpt`、`.onnx` 都可以 |
| `cpu_duck.py` | 一台标称参数的机器人，在 CPU 上运行导出的策略文件 |

## 约定

- 关节次序：左腿 5（髋偏航、髋横滚、髋俯仰、膝、踝）、头颈 4（颈俯仰、头俯仰、头偏航、头横滚）、右腿 5。动作、观测、固件相同。
- 观测 61 个数：角速度 3、重力方向 3、关节角 14（减去站姿）、关节速度 14、上一步的动作 14、指令 13（速度 3、头部姿态 4、身体姿态 6）。
- 四元数写成 (w, x, y, z)；长度米、角度弧度、时间秒，其他单位写在名字里（`_deg`、`_ms`）。

## 修改的位置

| 要修改的内容 | 位置 |
| --- | --- |
| 一个动作的奖励 | `miniduck_sim/tasks/<动作>.py` 的 `WEIGHTS` |
| 随机化的范围 | `miniduck_sim/randomization.py` 的 `RANGES` |
| 训练轮数与附加功能 | `training/train.py` 的 `RECIPES` |
| 增加一个动作 | 新建 `tasks/<动作>.py`，在 `env.py` 的 `TASKS`、`SKILLS` 与 `train.py` 的 `RECIPES` 各加一行 |

## 检查

```
uv run ruff check .        # 代码写法
uv run lint-imports        # 依赖方向
```
