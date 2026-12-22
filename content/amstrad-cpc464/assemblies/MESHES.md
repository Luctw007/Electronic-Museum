# MESHES.md — 占位网格说明（amstrad-cpc464）

本目录（`assemblies/`）下 3 个 glTF 均为 TASK-353-C 自产**占位盒**（单位盒：8 顶点 / 12 三角面，半长 0.5，居中于原点），用于让 `mesh_ref` 通过 R-016/R-041/R-090 校验并占住装配层级中的网格引用位。未来替换为真实网格时的目标外观与尺寸依据如下。

| 文件 | node 名 | 未来目标外观 | 尺寸依据 | 资料来源 |
|---|---|---|---|---|
| keyboard_chassis.gltf | keyboard_chassis | 一体化键盘主机：键盘矩阵 + 内置磁带机 + Z80 主板 | 约 50 cm 宽 × 20 cm 深 × 5 cm 高（键盘机箱，需核实） | CPCWiki（尺寸「需核实」） |
| monitor.gltf | monitor | 专用 CRT 显示器：单色或彩色 | 约 30 cm 宽 × 30 cm 高 × 35 cm 深（12 英寸 CRT，需核实） | CPCWiki（「需核实」） |
| power_supply.gltf | power_supply | 外置电源适配器 | 视配置（需核实） | CPCWiki（「需核实」） |

> 替换注意：真实网格须遵守规范 §1.3（米、Y-up、右手系）与 §1.4（glTF 2.0）。CPC 464 存世实机与图纸相对丰富，尺寸以 Amstrad 手册与复刻机实测为准，上表为 03 线调研近真值；正式建模请以《Amstrad CPC 464 User Manual》与可考档案为准。
