# 第三天 · 奖励设计、域随机化与导出试跑

第三天直播（1.5–2 小时）拆解走路任务的各项奖励与设计原则、6000 轮正式训练命令与训练曲线读法、仿真对齐与 19 项统一域随机化及三项余量，最后动手修改一项奖励权重从 `checkpoints/walk.ckpt` 继续训练、批量评测，并导出策略拖入网页仿真台试跑。

## 动手代码与常用命令

- **课上动手**：[`notebooks/03_day3/01_reward.ipynb`](https://github.com/sunshineharry/Xbotics-MiniDuck-Live-Course/blob/main/notebooks/03_day3/01_reward.ipynb) —— 查看奖励权重表与 19 项随机化表，调高转向跟踪权重 `track_turn` 后从 `checkpoints/walk.ckpt` 续训、批量评测并导出。
- **正式训练、评测与导出**：

```bash
source .envrc

uv run python -m training.train walk --out runs/walk --num-envs 2048
uv run python -m training.evaluate walk --checkpoint runs/walk/last.ckpt --out runs/walk/exam
uv run python -m deploy.export walk --checkpoint runs/walk/last.ckpt --out runs/walk/2026-11-26-hd1910/velstand-slope
```

导出完成后，将生成的 `velstand_slope.onnx` 与 `velstand-flat.json` 一起拖入 <a href="../web-sim/index.html" target="_blank" rel="noopener">在线网页仿真台</a> 或本机仿真台即可试跑。

## 课件

```{include} ../_slides/day3.md
```
