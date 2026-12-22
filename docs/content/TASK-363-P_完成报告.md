# TASK-363-P 完成报告（真跑联动文案 v5）

## 一、任务概述

执行 363-P：接续 358-P《真跑联动文案 v4》，滚动续出 v5，登记 altair-8800 已于 363-F 转产真实网格后的联动文案口径。本卡为纯文档卡，只写清单级文案，不产包、不 allocate、不改 gateway.py、不改 content 包。

## 二、交付物

- `repo/docs/research/真跑联动文案v5_363P.md`（新增，11748 字节）

## 三、内容要点

- 沿用母本 v4 体例（联动文案结构、口径、字段）滚动至 v5：前轮结论回顾、gateway.py EMULATORS 注册表、content 包 emulator 字段扫描、altair-8800 联动文案（接线 / 启停 / 演示流程 / sink 衔接 / 清单级引用）、与上版差异、结论建议、边界声明八段结构完整保留。
- 新增「363-F 真实网格转产登记」一节：登记 6 装配（chassis / front_panel / cpu_board / s100_backplane / power_supply / expansion_card）由占位盒转产为原创真实网格（16 顶点 / 24 三角面、base64 内嵌、无贴图），列出逐件近似尺寸（均标「需核实」），并对照 front_panel 承载的 24 个开关/灯组件。
- 明确网格转产对真跑联动口径「不变」：`runtime.emulator = simh-altair8800`（gateway 已注册，358-P 已核实）、`input_map`（8 项）、`output_sinks`（2 项）均未随转产改动。
- 无来源史实与精确参数一律标「需核实」（真机键位对应、启动命令与横幅、寻址位数、DEPOSIT NEXT 推进方式、灯条产帧、网格精确尺寸等）。

## 四、自证

- 交付物字节数（Get-Item .Length）：**11748 字节**。
- 文案节选（4.3 影响项）："**不变口径**：`runtime.emulator = simh-altair8800`（gateway 已注册）、`input_map`（8 项）、`output_sinks`（2 项）均未随网格转产而改动。"

## 五、遗留/未做

- 继承 v4 两项需核实：(a) 数据拨键 `sw_data_00..07` 无 `input_map` 动作；(b) 灯条 `indicator_lamps_0` 后端不产帧、无显示数据来源，本卡仅登记、不解决。
- 网格精确尺寸与内部结构待 MITS 手册复核，均标「需核实」。
- 未下载任何 ROM/BIOS/固件/二进制/模拟器/贴图；未产包、未 allocate、未改 jsonl、未改 content 包。
- 01 侧 AABB 拾取复验（换网格后点选命中）由 01 线执行，本线不触碰；git 收口由统筹负责，本线未做任何 git 操作。

## 六、与任务书漂移

无实质漂移：交付物路径、体例、红线均按任务书执行；仅在 v5 内新增「网格转产登记」一节以承接 363-F 推进，属任务书要求的登记范围。
