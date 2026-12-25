# 机器人模型

现役硬件 `2026-11-26-hd1910`：约 0.79 千克、25 厘米高，14 个关节用飞特 HD-1910 舵机，体板 6 V 稳压供电。

| 文件 | 内容 | 来历 |
| --- | --- | --- |
| `robot.xml` | 机器人：15 个刚体、14 个关节，每个关节串一个齿隙铰（`passive_*_backlash`），全身零件都会碰 | 上游 microduck_rl 的结构，换了我们的电池盒与支架 |
| `assets/` | 38 个网格 | 上游，电池盒与支架是我们的；许可见仓库根的 `LICENSE-MODELS.md` |
| `ball.xml` | 踢球用的球：直径 70 毫米、15 克 | 上游 |
| `mass.json` | 每个刚体的质量、重心与惯量，`robot.xml` 里的数就是它 | 按 2026-11-07 实称分段：单腿 119 克、躯干连脖子电池 331 克、头 223 克 |
| `servo_hd1910_m6.json` | HD-1910 的 BAM M6 参数 | LuwuDynamics/xgoduck_rl 公开的辨识结果，Apache-2.0，许可原文在 `LICENSE-servo_hd1910_m6` |
| `hardware.json` | 硬件版本号、舵机刚度与刻度、供电 | 刚度与固件 `hardware_profile.cpp` 的 `kpTraining` 是同一个数，改一边必须改另一边 |

碰撞体的名字以 `_collision` 结尾，仿真按这个名字分配接触方式；新加的零件要照这样起名。

## 换了硬件怎么改

1. 结构件：在 SolidWorks 里改（`cad/`），导出网格放进 `assets/`，用 `cad/tools/check_mesh_frame.py` 核对坐标系；
   质量用 `cad/tools/mass_properties.py patch` 写进 `robot.xml` 与 `mass.json`。
2. 舵机：换参数文件，在 `hardware.json` 里改 `params`、`kp`、刻度与供电；控制方式不同的再改 `servo.py`。
3. `hardware.json` 的 `id` 换成新日期，重训，导出到 `policies/<新版本>/`，固件里的档案换到新版本。
