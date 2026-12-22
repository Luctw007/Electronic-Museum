# MESHES.md — 占位网格说明（atari-800xl）

本目录（`assemblies/`）下 5 个 glTF 均为 TASK-368-B 自产**占位盒**（单位盒：8 顶点 / 12 三角面，半长 0.5，居中于原点），用于让 `mesh_ref` 通过 R-016/R-041/R-090 校验并占住装配层级中的网格引用位。未来替换为真实网格时的目标外观与尺寸依据如下。

| 文件 | node 名 | 未来目标外观 | 尺寸依据 | 资料来源 |
|---|---|---|---|---|
| case.gltf | case | 机箱：楔形键盘一体机身，深棕/米色塑料外壳 | 约 34 cm 宽 × 20 cm 深 × 6 cm 高（「需核实」） | [S139] |
| keyboard.gltf | keyboard | 全行程键盘：完整字母键区 + START/SELECT/OPTION/HELP 等功能键 | 与机箱同宽，键位布局按 800XL 美版（「需核实」） | [S139] |
| cartridge_slot.gltf | cartridge_slot | 卡带槽：顶部中央插入式卡带口 | 约 8 cm 宽（「需核实」） | [S139] |
| motherboard.gltf | motherboard | 主板：6502C + ANTIC/GTIA/POKEY + 64KB 内存 | 约 30 × 15 cm（「需核实」） | [S139] |
| ports.gltf | ports | 接口面板：两个手柄口、PBI 并行总线口、电源开关 | 机身右侧/后面板（「需核实」） | [S139] |

> 替换注意：真实网格须遵守规范 §1.3（米、Y-up、右手系）与 §1.4（glTF 2.0）。Atari 800XL 存世实机与拆解资料相对丰富，尺寸以 Atari 800XL 服务手册与实机实测为准，上表为 03 线调研近真值；PBI 针脚定义、键盘矩阵与外壳精确尺寸待核实，正式建模请以可考档案为准。
