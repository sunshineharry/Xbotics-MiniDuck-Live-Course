# 小鸭子 MiniDuck 强化学习直播课

<div class="orca-open-hero">
  <span class="orca-kicker">纯仿真强化学习直播课 · TorchRL + PyTorch Lightning</span>
  <p class="orca-hero-sub">MiniDuck 是一台高约 25 厘米、重约 0.79 千克的双足机器人，行走、起身与前滚翻都由神经网络控制。一节先导课装好环境，三天直播各 1.5–2 小时，从认识机器人与强化学习问题讲到 PPO 与 TorchRL + Lightning 训练，再到奖励设计、19 项域随机化、续训评测并导出策略在浏览器仿真台里运行。</p>
  <div class="orca-actions">
    <a class="orca-btn orca-btn-primary" href="prep.html">开始先导课：安装环境</a>
    <a class="orca-btn orca-btn-secondary" href="web-sim/index.html" target="_blank" rel="noopener">打开在线网页仿真台</a>
  </div>
</div>

## 1. 课程内容

<div class="orca-grid-2">
  <div class="orca-card">
    <div class="orca-card-body">
      <span class="orca-kicker">先导课</span>
      <h3><a href="prep.html">仿真环境安装</a></h3>
      <p>检查显卡、安装 <code>git</code>/<code>gcc</code>/<code>ffmpeg</code> 与 <code>uv</code>、拉取仓库、一键装依赖，在 JupyterLab 与网页仿真台里确认环境就绪。</p>
    </div>
  </div>

  <div class="orca-card">
    <div class="orca-card-body">
      <span class="orca-kicker">第一天 · 1.5–2 小时直播</span>
      <h3><a href="course/day1.html">认识 MiniDuck 与强化学习问题</a></h3>
      <p>认识小鸭子的 15 颗舵机、IMU 与 20 毫秒控制闭环、61 维观测、14 维动作、奖励、回报、策略与价值；运行 <code>notebooks/01_day1/01_env.ipynb</code>。</p>
    </div>
  </div>

  <div class="orca-card">
    <div class="orca-card-body">
      <span class="orca-kicker">第二天 · 1.5–2 小时直播</span>
      <h3><a href="course/day2.html">PPO 原理与 TorchRL + Lightning 实战</a></h3>
      <p>理解策略梯度、TorchRL 与 Lightning 的 <code>trainer.fit(model, data)</code> 架构、优势、Actor-Critic 与 PPO 裁剪；运行 <code>notebooks/02_day2/01_train.ipynb</code> 训 300 轮。</p>
    </div>
  </div>

  <div class="orca-card">
    <div class="orca-card-body">
      <span class="orca-kicker">第三天 · 1.5–2 小时直播</span>
      <h3><a href="course/day3.html">奖励设计、域随机化与导出试跑</a></h3>
      <p>拆解走路奖励项与 6000 轮训练曲线、19 项统一域随机化与三项余量；运行 <code>notebooks/03_day3/01_reward.ipynb</code> 改奖励续训、评测并导出到网页仿真台试跑。</p>
    </div>
  </div>
</div>

## 2. 代码仓库一览

课程全部动手代码收在 [GitHub 仓库](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course) 的 `notebooks/` 下，按上课顺序编号：

| 目录 | 用途 |
| --- | --- |
| [`notebooks/00_prep/`](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course/tree/main/notebooks/00_prep) | 先导课：`01_check.ipynb` 检查显卡与仿真环境 |
| [`notebooks/01_day1/`](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course/tree/main/notebooks/01_day1) | 第一天：`01_env.ipynb` 随机动作、观测、奖励与录像 |
| [`notebooks/02_day2/`](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course/tree/main/notebooks/02_day2) | 第二天：`01_train.ipynb` 用 TorchRL + Lightning 跑通 300 轮 PPO 训练 |
| [`notebooks/03_day3/`](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course/tree/main/notebooks/03_day3) | 第三天：`01_reward.ipynb` 奖励与随机化配置、续训、评测与导出试跑 |
| `miniduck_sim/`、`training/`、`deploy/` | 三包结构：仿真环境与 19 项随机化、TorchRL + Lightning 训练与评测、策略导出 |
| `policies/`、`checkpoints/`、`web_sim/` | 出厂默认策略、第三天续训起点 `walk.ckpt`、浏览器实时仿真台 |

```{toctree}
:hidden:
:caption: 课程目录

prep
course/day1
course/day2
course/day3
```
