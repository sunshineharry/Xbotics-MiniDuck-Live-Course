# 课程动手代码

在仓库根目录启动 JupyterLab，按编号依次打开：

```bash
uv run jupyter lab
```

| 顺序 | 文件 | 内容 |
| --- | --- | --- |
| 先导课 | [`00_prep/01_check.ipynb`](00_prep/01_check.ipynb) | 检查显卡与仿真环境 |
| 第一天 | [`01_day1/01_env.ipynb`](01_day1/01_env.ipynb) | 让小鸭子做随机动作，查看观测、奖励、回合与回报 |
| 第二天 | [`02_day2/01_train.ipynb`](02_day2/01_train.ipynb) | 用 TorchRL 编写 `PPOModule` 与 `RolloutData`，用 Lightning 的 `fit` 训练 300 轮，比较训练前后的行走 |
| 第三天 | [`03_day3/01_reward.ipynb`](03_day3/01_reward.ipynb) | 奖励与随机化配置、续训、评测与导出试跑 |

- **显存**：训练默认并行 2048 台机器人，约占 6 GB。显存 8 GB 时把 `num_envs` 改成 1024，显存 16 GB 以上时可以改成 4096（约 11 GB）。
- **首次运行**：仿真程序需要为当前显卡编译一次，约需一分钟，之后只需几秒。
- **重新运行**：显存由 notebook 的内核占用，换下一本之前，先在 JupyterLab 的菜单里关闭当前内核（Kernel → Shut Down Kernel）。
- **第三天的起点** [`checkpoints/walk.ckpt`](../checkpoints) 是完整训练 6000 轮的存档，包含策略网络、价值网络、归一化参数与优化器状态。`policies/` 中的 `.onnx` 只包含策略，不能用来继续训练。
