# 任务 308-D（03 线）：第三批 none 机型 6 台内容侧标注复核卡

> 编号：TASK-308-D · 所属：03 内容线（研究卡）· 本轮 03 线共 20 个子任务（轻量件）。
> 背景：第三批 6 台 emulator=none（Archimedes / ZX81 / SGI Indigo / Compaq Portable / Whirlwind / Newton），产包时演示走「静态 + 原理动画」，THIRD_PARTY 与 annotations 素材取用有专门口径。本任务做 6 台内容侧标注复核：无模拟器声明、需核实标注、annotations 素材取用口径逐台核对。只改 03 目录，纯复核+文档，不产包。

## 1. 适用账号

03 执行账号（内容/研究）。只改 `D:\work\03\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. 6 台研究卡（只读）：`D:\work\03\repo\docs\research\hall-personal-batch2\15_AcornArchimedes.md`、`16_SinclairZX81.md`、`17_CompaqPortable.md`；`hall-workstation\04_SGIIndigo.md`；`hall-mainframe\15_Whirlwind.md`；`hall-phone\09_AppleNewton.md`。
2. 6 台口径卡（只读）：`D:\work\03\repo\docs\research\hall-personal-batch2\25_AcornArchimedes产包口径卡.md`、`26_SinclairZX81产包口径卡.md`、`27_CompaqPortable产包口径卡.md`；`hall-workstation\05_SGIIndigo产包口径卡.md`；`hall-mainframe\19_Whirlwind产包口径卡.md`；`hall-phone\14_AppleNewton产包口径卡.md`。
3. `D:\work\03\repo\docs\research\第三批annotations素材预填卡_v1.md` —— 303-F 素材映射母本（只读）。

## 3. 交付物（路径列表）

- [ ] `D:\work\03\repo\docs\research\第三批none机型6台标注复核_v1.md`（≥2000 字节）：①6 台逐台复核表（无模拟器声明/静态+原理动画口径/需核实标注/THIRD_PARTY 处理口径/annotations 取用命中）；②标注缺口登记（只列不改）；③复核结论（6 台 none 口径齐备声明）。
- [ ] `D:\work\03\repo\docs\TASK-308-D_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：只复核不改原文；不产包、不改 jsonl、不 allocate、不代产包 annotations。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\03\repo`：

1. 门禁只读复测（预期 59/59 或更高全 PASS、rc=0）：
   ```
   py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
2. 复核卡自证：贴字节数（>2000）+ 6 台复核表命中 + 标注缺口登记 + 复核结论行。

## 5. 红线

- 只复核不改原文；不产包、不改 jsonl、不 allocate、不代产包 annotations。
- 零联网零下载；不下载 / 不启动任何二进制、模拟器进程。
- 不臆造：none 口径以口径卡实值为准，未核实标「需核实」。
- 只改 03 目录；不改 01/02/04/05 线。
- 完成报告 500–600 字（不含日志块）；不含任何 git/代理/PAT/推送条款。

## 6. 积分预算上限

≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径

写至 `D:\work\03\repo\docs\TASK-308-D_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章命令原始日志与退出码、「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行上下文：适用账号、前置文件绝对路径、交付物与边界、验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒账号只读本文即可执行；若前置路径与本文不一致，以仓库实际为准并在「漂移」节回写。
