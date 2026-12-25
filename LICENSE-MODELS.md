# 3D 模型与舵机参数的许可

本仓代码使用 Apache-2.0（见 `LICENSE`）。

`miniduck_sim/model/assets/*.stl` 里，除下面两个之外的全部网格来自
[pollen-robotics/microduck_rl](https://github.com/pollen-robotics/microduck_rl)，
版权归 **Pollen Robotics**，许可为
**Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International（CC BY-NC-SA 4.0）**：

- 摘要：https://creativecommons.org/licenses/by-nc-sa/4.0/
- 法律文本：https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode

我们对模型做了修改：换了电池（新增 `battery_box.stl`、`battery_bracket.stl` 两个网格，
来自我们自己的 SolidWorks 设计），并按 SolidWorks 重算了躯干的质量属性。
按 CC BY-NC-SA 4.0，改编后的网格同样以 CC BY-NC-SA 4.0 授权，**不得用于商业目的**。

`miniduck_sim/model/*.xml`（MJCF 机器人描述）来自同一上游，许可为 Apache-2.0。

舵机参数 `miniduck_sim/model/servo_hd1910_m6.json` 来自
[LuwuDynamics/xgoduck_rl](https://github.com/LuwuDynamics/xgoduck_rl)，许可为 Apache-2.0，原文见同目录的 `LICENSE-servo_hd1910_m6`。
