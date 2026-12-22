# MESHES.md — 真实低模网格说明（ibm-701）

> 本目录（`assemblies/`）下 5 个 glTF 为 TASK-393-C **03 线自建真实低模网格**（非单位占位盒），由 `box` 与低边数棱柱拼装，手写 glTF buffer，单节点单网格、节点名 = `node_id`、纹理数 0。
> 生成口径见 `03/repo/_gen_388c_g.py` 的低模手法（388 轮定型，393 轮复用）；交付前临时脚本已删除，本文数值为脚本实测落盘值。

| 文件 | node 名 | 构成（部件数） | 顶点 | 三角面 | 字节 | 目标外观 | 尺寸依据 |
|---|---|---|---:|---:|---:|---|---|
| cpu_cabinet.gltf | cpu_cabinet | 5（柜体 + 顶盖 + 三排抽屉面板） | 40 | 60 | 5,289 | 中央处理机柜：真空管运算与控制 | 约 2 m 高（「需核实」） |
| williams_tube.gltf | williams_tube | 5（柜体 + 两块管面 + 两只管颈） | 72 | 124 | 6,419 | Williams 管存储机柜：阴极射线管阵列 | 机柜级（「需核实」） |
| tape_drive.gltf | tape_drive | 6（双柜 + 四盘） | 112 | 200 | 8,385 | 双磁带机：数据 I/O | 机柜级（「需核实」） |
| console.gltf | console | 4（台体 + 斜面 + 灯排 + 开关排） | 32 | 48 | 4,365 | 操作控制台：指示灯与拨键开关 | 台面级（「需核实」） |
| printer.gltf | printer | 4（机柜 + 出纸台 + 卷纸 + 纸道） | 48 | 80 | 4,927 | 行式打印机：输出 | 机柜级（「需核实」） |

合计：**304 顶点 / 512 三角面 / 29,385 字节**（5 件逐件实测）。

## 口径说明

- 单位：米、Y-up、右手系；整机位于原点，各柜按 `meta.json` 的 `transform.translation` 就位。
- 材质：仅 `baseColorFactor`（metallic 0.15 / roughness 0.78），**无贴图、无外部纹理、无动画**。
- 预算：单件顶点 32–112，均落在规范 L2 预算内；`budget_check.py` 逐件可复核（纹理 0）。
- **尺寸是建模尺寸，不是史实尺寸**：上表「尺寸依据」列凡写「需核实」者，均沿用库内研究卡 `hall-mainframe/18_IBM701.md` 的定性描述，不把建模值当实测数据展示。

---

> 复核：`python //LUCTW/work/02/repo/tools/validate/validate.py content/ibm-701 | tail -2` → 总计 78 条：PASS 78，FAIL 0；R-090 逐件节点名核对通过。
