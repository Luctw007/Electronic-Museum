# MESHES.md — 占位网格说明（atari-800）

本目录（`assemblies/`）下 5 个 glTF 均为 TASK-358-B 自产**占位盒**（单位盒：8 顶点 / 12 三角面，半长 0.5，居中于原点），用于让 `mesh_ref` 通过 R-016/R-041/R-090 校验并占住装配层级中的网格引用位。未来替换为真实网格时的目标外观与尺寸依据如下。

| 文件 | node 名 | 未来目标外观 | 尺寸依据 | 资料来源 |
|---|---|---|---|---|
| case.gltf | case | 键盘一体机箱：顶部卡带槽开槽 | 约 40 cm 宽 × 30 cm 深 × 10 cm 高（需核实） | 研究卡 19_Atari800.md（S139） |
| keyboard.gltf | keyboard | 一体式键盘：字母键 + START/SELECT/OPTION/RESET 功能键 | 与机箱一体（需核实） | 研究卡 19_Atari800.md（S139） |
| cartridge_slot.gltf | cartridge_slot | 卡带槽：位于主机顶部 | 依 ROM 卡带尺寸（需核实） | 研究卡 19_Atari800.md（S139） |
| motherboard.gltf | motherboard | 主板：6502 + ANTIC/GTIA/POKEY 三芯片 + RAM | 机箱内板卡（需核实） | 研究卡 19_Atari800.md（S139） |
| ports.gltf | ports | 接口面板：四控制器接口 + 电源开关 | 机箱侧面（需核实） | 研究卡 19_Atari800.md（S139） |

> 替换注意：真实网格须遵守规范 §1.3（米、Y-up、右手系）与 §1.4（glTF 2.0）。Atari 800 存世实机与图纸相对丰富，尺寸以 Atari 官方手册与复刻机实测为准，上表为 03 线调研近真值；正式建模请以《Atari 800 Operator's Manual》与可考档案为准。
