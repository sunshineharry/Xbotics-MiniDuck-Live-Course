# 第二天 · PPO 原理与 TorchRL + Lightning 实战

第二天直播（1.5–2 小时）从策略梯度的直觉讲起，梳理 TorchRL 与 PyTorch Lightning 组成的 `trainer.fit(model, data)` 训练架构，再把优势函数、Actor-Critic、PPO 裁剪与三种算法同训 1500 轮的直观对比串成一条主线，最后在 notebook 里亲手跑通 300 轮 PPO 行走训练。

## 动手代码

在课程目录运行 `uv run jupyter lab`，打开 [`notebooks/02_day2/01_train.ipynb`](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course/blob/main/notebooks/02_day2/01_train.ipynb) —— 创建 2048 台并行行走环境，组装 `PPOModule` 与 `RolloutData`，用 `L.Trainer` 训练 300 轮并评测、观看行走录像。

## 课件

```{include} ../_slides/day2.md
```
