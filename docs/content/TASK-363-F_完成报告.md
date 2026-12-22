# TASK-363-F 完成报告（占位盒转产续卡 · altair-8800 1 包）

## 一、任务概述

执行 363-F：按 348-O 方案转产 1 个占位盒（P0-A 剩余 4 包中按第 2 波顺位选 altair-8800），产出 assemblies 真实网格。

## 二、交付物

- `content/altair-8800/assemblies/` 6 个 glTF（chassis / front_panel / cpu_board / s100_backplane / power_supply / expansion_card）从占位盒替换为**原创真实网格**（16 顶点 / 24 三角面，主体盒 + 细节盒，base64 内嵌）。
- `meta.json`：6 装配 transform 按真实尺寸重排（chassis 落地 y=+0.09、front_panel 前置、背板/电源后置、CPU 板/扩展卡右置拔出示意）。
- `assemblies/MESHES.md`：改写为真实网格说明（逐件尺寸 + 装配布局）。
- `THIRD_PARTY.md`：增「原创」行 6 条 + 声明改「原创真实网格 16 顶点/24 三角面」。

## 三、验收证据

- `validate.py altair-8800`：**84 PASS / 0 FAIL**（R-090 网格节点名对应、R-091 THIRD_PARTY 三件套全过）。
- `model_check.py altair-8800`：6 网格 **MR-01~04 全过**（三角面 24 ≤ 20000、无贴图、无扩展）。

## 四、与任务书差异（漂移回写）

- 任务书「P0-A 剩余 4 包中选一」，本卡按 348-O 第 2 波首顺位选 **altair-8800**（348-O §2.7：第 2 波 altair-8800 → data-general-nova），符合 358 轮总览「下轮建议」。
- 转产为 6 装配（非 5 件），与 altair-8800 既有 meta 装配数一致；网格为「主体盒 + 细节盒」原创简化模型，非高精度真实模型，尺寸标「需核实」。

## 五、遗留/未做

- 网格为简化原创模型（非高模），精确尺寸与内部结构待 MITS 手册复核，全部标「需核实」。
- 未下载任何贴图/手册图/ROM/固件；Altair BASIC 版权红线段保留不动。
- 01 侧 AABB 拾取复验（换网格后点选/高亮命中）须由 01 线执行，本线不触碰。
- 占位盒转产 P0-A 剩余 3 包（data-general-nova、hp-2100、vax11）+ P0-B 5 包仍待后续产包线。
- git 收口由统筹负责，本线未做 git 操作。
