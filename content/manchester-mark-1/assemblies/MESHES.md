# MESHES.md — 真实低模网格说明（manchester-mark-1）

> 本目录（`assemblies/`）下 6 个 glTF 为 TASK-398-D **03 线自建真实低模网格**（非单位占位盒），由 `box` 与低边数棱柱拼装，手写 glTF buffer，单节点单网格、节点名 = `node_id`、纹理数 0。

| 文件 | node 名 | 构成（部件数） | 顶点 | 三角面 | 字节 | 目标外观 | 尺寸依据 |
|---|---|---|---:|---:|---:|---|---|
| manchester_mark1.gltf | manchester_mark1 | 1（低矮底座平台） | 8 | 12 | 1,042 | 整机底座：多机柜落地 | 房间级（「需核实」） |
| cpu_cabinet.gltf | cpu_cabinet | 2（柜体 + 顶盖） | 16 | 24 | 1,627 | 中央处理机柜：真空管逻辑与变址寄存器 | 约 2 m 高（「需核实」） |
| williams_tube.gltf | williams_tube | 2（柜体 + 管颈） | 16 | 24 | 1,636 | Williams 管存储机柜：阴极射线管阵列 | 机柜级（「需核实」） |
| drum_storage.gltf | drum_storage | 2（柜体 + 卧式磁鼓） | 16 | 24 | 1,614 | 磁鼓存储机柜：旋转磁鼓 | 机柜级（「需核实」） |
| console.gltf | console | 2（台体 + 斜面） | 16 | 24 | 1,601 | 操作控制台：指示灯与拨键开关 | 台面级（「需核实」） |
| tape_reader.gltf | tape_reader | 2（机身 + 读带槽） | 16 | 24 | 1,631 | 纸带机：程序与数据 I/O | 台面级（「需核实」） |

合计：**88 顶点 / 132 三角面 / 9,151 字节**（6 件逐件实测）。

## 口径说明

- 单位：米、Y-up、右手系；整机位于原点，各柜按 `meta.json` 的 `transform.translation` 就位。
- 材质：仅 `baseColorFactor`（metallic 0.15 / roughness 0.78），**无贴图、无外部纹理、无动画**。
- 预算：单件顶点 8–16，均落在规范 L2 预算内；`budget_check.py` 逐件可复核（纹理 0）。
- **尺寸是建模尺寸，不是史实尺寸**：上表「尺寸依据」列凡写「需核实」者，均沿用库内研究卡 `hall-mainframe/17_ManchesterMark1.md` 的定性描述，不把建模值当实测数据展示。

---

> 复核：`python tools/validate/validate.py content/manchester-mark-1 | tail -2` → 总计 78 条：PASS 78，FAIL 0；R-090 逐件节点名核对通过。
