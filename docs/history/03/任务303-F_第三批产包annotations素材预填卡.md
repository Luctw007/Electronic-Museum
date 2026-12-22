# 任务 303-F（03 线）：第三批产包 annotations 素材预填卡

> 编号：TASK-303-F · 所属：03 内容线（内容包素材）· 本轮 03 线共 20 个子任务（轻量件）。
> 背景：第三批 10 台研究卡五要素（含部件分解）已齐，产包待定案。产包六件之一 annotations 需以研究卡部件分解为素材源。本任务做 annotations 素材预填卡：10 台逐台部件→标注素材映射清单，供产包时取用。只改 03 目录，纯文档清单。

## 1. 适用账号

03 执行账号（内容/研究）。只改 `D:\work\03\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. 第三批 10 台研究卡（只读，路径同 262-B 前置清单）：`D:\work\03\repo\docs\research\hall-mainframe\14_IBMSystem370.md`、`15_Whirlwind.md`；`D:\work\03\repo\docs\research\hall-personal-batch2\12_MSX2代表_第三批.md`、`13_MacintoshPlus.md`、`14_IBMPCXT.md`、`15_AcornArchimedes.md`、`16_SinclairZX81.md`、`17_CompaqPortable.md`；`D:\work\03\repo\docs\research\hall-workstation\04_SGIIndigo.md`；`D:\work\03\repo\docs\research\hall-phone\09_AppleNewton.md`。
2. `D:\work\03\repo\docs\research\第三批五要素抽检_v1.md` —— 部件分解汇总母本（只读）。
3. `D:\work\02\repo\docs\内容包与目录规范_v0.6.md` —— annotations 字段口径（只读）。

## 3. 交付物（路径列表）

- [ ] `D:\work\03\repo\docs\research\第三批annotations素材预填卡_v1.md`（≥2500 字节）：①10 台逐台部件→标注素材映射表（L0 整机/L1 部件/L2 子部件/L3 代表件 层级建议）；②素材缺口登记（研究卡未覆盖的部件列建议，不改研究卡）；③取用声明（产包时按本卡取用，不代产包）。
- [ ] `D:\work\03\repo\docs\TASK-303-F_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不实际产包、不改 jsonl、不 allocate；不改研究卡原文；不改 01/02/04/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\03\repo`：

1. 门禁只读复测（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
2. 素材卡自证：贴字节数（>2500）+ 10 台映射表命中 + 取用声明行。

## 5. 红线

- 不产包、不改 jsonl、不 allocate；不改研究卡原文。
- 零联网零下载；不下载 / 不启动任何二进制、模拟器进程。
- 不臆造：部件分解以研究卡为准，无源标「需核实」。
- 只改 03 目录；不改 01/02/04/05 线。
- 完成报告 500–600 字（不含日志块）；不含任何 git/代理/PAT/推送条款。

## 6. 积分预算上限

≤ 240 积分。

## 7. 完成报告路径

写至 `D:\work\03\repo\docs\TASK-303-F_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章命令原始日志与退出码、「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行上下文：适用账号、前置文件绝对路径、交付物与边界、验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒账号只读本文即可执行；若前置路径与本文不一致，以仓库实际为准并在「漂移」节回写。
