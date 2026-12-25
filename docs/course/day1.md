# 第一天 · 认识 MiniDuck 与强化学习问题

第一天直播（1.5–2 小时）从认识小鸭子双足机器人的基本参数、六个出厂动作、舵机、IMU 与 20 毫秒控制闭环开始，通过直观画面与具体数字建立智能体与环境交互、奖励、回报、折扣、策略、状态价值与动作价值的概念，拆解小鸭子的 61 维观测与 14 维动作，最后动手运行仿真环境。

## 动手代码

在课程目录运行 `uv run jupyter lab`，打开 [`notebooks/01_day1/01_env.ipynb`](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course/blob/main/notebooks/01_day1/01_env.ipynb)，依次体验 `DuckEnv` 创建、环境重置、全零动作、随机动作回报累计与录像播放。

## 课件

```{include} ../_slides/day1.md
```
