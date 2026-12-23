# MESHES.md — 真实低模网格说明（univac-1）

> 本目录（`assemblies/`）下 5 个 glTF 为 TASK-398-H **03 线自建真实低模网格**（原 TASK-193-A 占位盒已替换），由 `box` 与低边数棱柱拼装，手写 glTF buffer，单节点单网格、节点名 = `node_id`、纹理数 0。

| 文件 | node 名 | 构成（部件数） | 顶点 | 三角面 | 字节 | 目标外观 | 尺寸依据 |
|---|---|---|---:|---:|---:|---|---|
| central_processor.gltf | central_processor | 2（柜体 + 顶盖） | 16 | 24 | 1,653 | 中央处理机柜：真空管逻辑电路 | 约 1.8 m 高 × 1.2 m 宽（「需核实」） |
| memory.gltf | memory | 2（柜体 + 卧式水箱） | 16 | 24 | 1,599 | 内存：水银延迟线存储器 | 机柜级（「需核实」） |
| tape_drive.gltf | tape_drive | 3（机身 + 左右两盘） | 24 | 36 | 2,259 | 磁带机：金属磁带驱动器 | 独立大型磁带驱动器（「需核实」） |
| console.gltf | console | 2（台体 + 斜面） | 16 | 24 | 1,608 | 控制台：拨键开关 + 指示灯 | 约 1.2 m 宽（「需核实」） |
| printer.gltf | printer | 2（机柜 + 出纸台） | 16 | 24 | 1,622 | 打印机：高速打印机 | 独立打印设备（「需核实」） |

合计：**88 顶点 / 132 三角面 / 8,741 字节**（5 件逐件实测）。

## 口径说明

- 单位：米、Y-up、右手系；整机位于原点，各柜按 `meta.json` 的 `transform.translation` 就位（translation 0 / 0.4 / 0.8 / 1.2 / 1.6 m 等距排布）。
- 材质：仅 `baseColorFactor`（metallic 0.15 / roughness 0.78），**无贴图、无外部纹理、无动画**。
- 预算：单件顶点 16–24，均落在规范 L2 预算内；`budget_check.py` 逐件可复核（纹理 0）。
- **尺寸是建模尺寸，不是史实尺寸**：上表「尺寸依据」列凡写「需核实」者，均沿用库内研究卡 `hall-mainframe/11_UNIVAC1.md` 的定性描述与 [S104]，不把建模值当实测数据展示。

---

> 复核：`python tools/validate/validate.py content/univac-1 | tail -2` → 总计 80 条：PASS 80，FAIL 0；R-090 逐件节点名核对通过。
