# 任务 323-C（03 线）：第三批 none 6 台装配口径深化 + 开产闸口基线快照 v1

> 编号：TASK-323-C · 所属：03 内容线 · 本轮 03 线共 20 个子任务（323-A~323-T）。
> 背景：318-C 已出第三批 meta/runtime 备底（10 台），308-F 已出 none 机型 6 台标注复核（0 缺口）。本任务把 none 6 台（Acorn Archimedes、Sinclair ZX81、SGI Indigo、Compaq Portable、Whirlwind、Apple Newton）的 meta/runtime/annotations 口径逐台固化（emulator 全 none、静态演示向），并做「开产闸口基线快照」：固化当前五件备底状态作为点头即开产的基线，复核待点头 3 项（不代点头）。只改 03 目录，纯文本，不产包、不 allocate。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\docs\research\第三批none机型6台标注复核_v1.md` —— 308-F 产物（6 台标注复核母本）。
2. `D:\work\03\repo\docs\research\第三批meta_runtime文本备底_v1.md` —— 318-C 产物（meta 五字段 + runtime 四字段母本）。
3. `D:\work\03\repo\docs\research\第三批产包内容侧五件就绪总检卡_v1.md` —— 318-D 产物（待点头 3 项遗留母本）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\research\第三批none6台装配口径与闸口基线_v1.md`（≥2200 字节）：①6 台逐台 meta/runtime 字段固化（emulator 全 none、media_hint/bios_required 逐台、静态演示向声明）；②6 台 annotations 口径（role 含「在整机」+ flow 叙事锚点，R-060「需核实」不进 role/flow）；③开产闸口基线快照（10 台五件备底状态固化 + 待点头 3 项照抄 318-D）；④版本治理声明。
- [ ] `D:\work\03\repo\docs\TASK-323-C_完成报告.md`。

> 边界：只写口径 + 快照文本，不写 content/<id>/、不产包、不改 jsonl、不 allocate、不代点头。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. 自证：贴交付物字节数（>2200）+ 6 台逐台字段表 + 闸口基线快照声明行命中 + 待点头 3 项照抄行命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 闸口基线只固化状态、不代点头；待点头 3 项照抄 318-D、不擅改口径。
- 只改 03 目录，不写 content/<id>/、不产包、不 allocate。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-323-C_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
