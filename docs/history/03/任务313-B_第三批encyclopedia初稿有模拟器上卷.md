# 任务 313-B（03 线）：第三批 encyclopedia 文本初稿·有模拟器上卷 v1

> 编号：TASK-313-B · 所属：03 内容线 · 本轮 03 线共 20 个子任务（313-A~313-T）。
> 背景：308-A 已确认第三批 10 台内容侧备料就绪，313-A 已出启动编排卡。本任务按编排卡生产顺序，产出有模拟器 4 台的前 2 台（System/370、MSX2）encyclopedia 文本初稿，供点头后 05 线装配进 content/<id>/encyclopedia.md。只改 03 目录，纯文本备料，不产包、不改 jsonl。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\docs\research\hall-mainframe\14_IBMSystem370.md` —— System/370 研究卡（证据 S119–S120）。
2. `D:\work\03\repo\docs\research\hall-personal-batch2\12_MSX2代表_第三批.md` —— MSX2 研究卡（证据 S78–S80）。
3. `D:\work\03\repo\docs\research\第三批产包内容侧启动编排卡_v1.md` —— 313-A 产物（生产顺序与五件分工）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\research\第三批encyclopedia文本初稿_有模拟器上卷_v1.md`：System/370 + MSX2 两台，每台 ≥2500 汉字；逐台含一句话定位/年代/关键参数/影响/模拟器口径/需核实标注；完整保留 [S119]–[S120]、[S78]–[S80] 出处编号；「需核实」只进正文与 THIRD_PARTY，不进 role/flow（R-060）。
- [ ] `D:\work\03\repo\docs\TASK-313-B_完成报告.md`。

> 边界：只写 docs 备料文本，不写 content/<id>/、不产包、不改 jsonl、不 allocate、不代点头。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. 自证：贴交付物字节数 + 两台字数（各 >2500）+ [S] 编号命中 + 需核实标注命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 模拟器口径照抄研究卡（hercules QPL / openmsx GPLv2），不自行改判。
- 产包过 02 线 validate：本任务只出文本初稿，不代产包、不 allocate、不代点头。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-313-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
