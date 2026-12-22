# 任务 313-E（03 线）：第三批 encyclopedia 文本初稿·none 六台下卷 v1

> 编号：TASK-313-E · 所属：03 内容线 · 本轮 03 线共 20 个子任务（313-A~313-T）。
> 背景：313-D 已出 none 上卷（Archimedes + ZX81 + SGI Indigo）。本任务按编排卡续产 none 6 台的后 3 台（Compaq Portable、Whirlwind、Apple Newton）encyclopedia 文本初稿，收口第三批 10 台文本备料。只改 03 目录，纯文本备料，不产包、不改 jsonl。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\docs\research\hall-personal-batch2\17_CompaqPortable.md` —— 研究卡（证据 S131–S132）。
2. `D:\work\03\repo\docs\research\hall-mainframe\15_Whirlwind.md` —— 研究卡（证据 S133–S134）。
3. `D:\work\03\repo\docs\research\hall-phone\09_AppleNewton.md` —— 研究卡（证据 S135–S136）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\research\第三批encyclopedia文本初稿_none下卷_v1.md`：Compaq Portable + Whirlwind + Apple Newton 三台，每台 ≥2500 汉字；逐台含一句话定位/年代/关键参数/影响/模拟器口径（均 `none`）/需核实标注；完整保留 [S131]–[S136] 出处编号；「需核实」只进正文与 THIRD_PARTY，不进 role/flow（R-060）。
- [ ] `D:\work\03\repo\docs\TASK-313-E_完成报告.md`。

> 边界：只写 docs 备料文本，不写 content/<id>/、不产包、不改 jsonl、不 allocate、不代点头。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. 自证：贴交付物字节数 + 三台字数（各 >2500）+ [S] 编号命中 + emulator="none" 标注命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 模拟器口径照抄研究卡（均 `none`，候选记 THIRD_PARTY），不自行改判、不下载候选模拟器。
- 产包过 02 线 validate：本任务只出文本初稿，不代产包、不 allocate、不代点头。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-313-E_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
