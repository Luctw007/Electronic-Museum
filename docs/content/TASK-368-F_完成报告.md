# TASK-368-F 完成报告（占位盒转产续卡 · data-general-nova）

## 一、任务概述

执行 368-F 占位盒转产续卡：按 348-O P0-A 顺位，把 data-general-nova 的 6 个占位盒替换为原创真实网格，产出 assemblies 真实网格并复核。

## 二、交付物

- `content/data-general-nova/assemblies/` 6 个 glTF 同名覆盖为**原创真实网格**（chassis、front_panel、cpu_board、memory_backplane、power_supply、io_interface；每件 16 顶点 / 24 三角面，主体盒 + 细节盒，base64 内嵌，无贴图）。
- `meta.json` 6 个装配 transform 按真实尺寸重排（机箱落地 y=0.14、前面板 z=+0.26、内存背板 z=−0.18、电源 z=−0.36、CPU 板右置 x=+0.32、I/O 左前置 x=−0.32）。
- `assemblies/MESHES.md` 改写为真实网格四要素表 + 装配布局；`THIRD_PARTY.md` 逐件增 6 行「原创」登记，原 4 条第三方行未动。
- 完成报告即本文。

## 三、验收证据

- `validate.py content/data-general-nova` → **84 PASS / 0 FAIL**，退出码 0。
- `model_check.py content/data-general-nova` → 6 件 MR-01~04 全 PASS（每件三角面 24 ≤ 20000，无贴图，无未知扩展）。
- 6 件 glTF 根节点 name 与装配 id 一致；近似尺寸按 348-O 目标外观（机箱约 0.48×0.27×0.50 m），精确值标「需核实」。

## 四、与任务书差异（漂移回写）

- 任务书要求在 P0-A 剩余 3 包（data-general-nova、hp-2100、vax11）中选一。按 348-O 第 2 波顺位（pdp11、pdp8、altair-8800 已先后转产），本轮选 **data-general-nova**，为剩余中顺位最先者。
- 任务书未要求改红线句；本卡保持其原口径 B 措辞，不擅自升级，留待 368-K 复核登记。

## 五、遗留/未做

- P0-A 剩余 **hp-2100、vax11** 两包仍为占位盒，待后续转产；P0-B 5 包未动。
- 真实尺寸、内部结构与面板细节待《Nova Programmer's Reference》与可考档案核实；THIRD_PARTY 红线段仍为口径 B。
- 01 侧按真实网格 AABB 复验点选/高亮未做（跨线职责）；不下载、不 allocate、不改 jsonl、不做 git。

## 六、转产要点

网格采用「主体盒 + 细节盒」两段式：机箱加顶部通风盒、前面板加拨键/LED 灯条、CPU 板加处理器芯片、内存背板加磁芯阵列、电源加变压器、I/O 加纸带读入槽；每件仅 24 三角面，既保留外形辨识度，又满足 L2 观察档预算。原 6 个装配 id、mesh_ref 路径与节点名均未变，01 侧渲染与拾取可按同名覆盖直接复验。转产日期 2026-12-08，原创行可自由再分发；本轮不涉及贴图与许可变更，精确尺寸与内部结构仍需核实。
