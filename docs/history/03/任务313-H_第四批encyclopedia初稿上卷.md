# 任务 313-H（03 线）：第四批 encyclopedia 文本初稿·上卷 v1

> 编号：TASK-313-H · 所属：03 内容线 · 本轮 03 线共 20 个子任务（313-A~313-T）。
> 背景：第四批 10 台候选四要素已齐（研究卡/口径卡/短卡/证据索引，303-Q 复核 0 缺口），但定案前仍备底 encyclopedia 文本。本任务产出前 5 台（Amstrad CPC 464、Atari 800、Nokia 5110、Motorola StarTAC、Manchester Mark 1）文本初稿。只改 03 目录，纯文本备料，不产包、不改 jsonl。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\docs\research\研究卡系列总索引_v2.md` —— 303-C 产物（第四批研究卡路径 + 证据段）。
2. `D:\work\03\repo\docs\research\第四批需核实标注汇总核对_v1.md` —— 308-J 产物（emulator 全 none + R-060）。
3. `D:\work\03\repo\docs\catalog\图鉴短卡文本_第四批全量_v1.md` —— 第四批短卡全量（一句话定位/参数口径）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\research\第四批encyclopedia文本初稿_上卷_v1.md`：Amstrad CPC 464 / Atari 800 / Nokia 5110 / StarTAC / Manchester Mark 1 五台，每台 ≥2500 汉字；逐台含定位/年代/关键参数/影响/模拟器口径（均 `none`）/需核实标注；保留各自 [S] 出处编号。
- [ ] `D:\work\03\repo\docs\TASK-313-H_完成报告.md`。

> 边界：只写 docs 备料文本，不写 content/<id>/、不产包、不改 jsonl、不 allocate、不代定案。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. 自证：贴交付物字节数 + 五台字数（各 >2500）+ [S] 编号命中 + emulator="none" 命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 模拟器口径照抄口径卡（均 `none`，候选标需核实），不自行改判。
- 产包过 02 线 validate：本任务只出文本初稿，不代产包、不 allocate、不代定案。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-313-H_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
