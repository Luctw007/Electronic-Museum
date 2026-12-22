# 任务 211-A（01 线）：第二批 SIMH 启动器参数核对卡 v2（hp2100 / nova / altair 三台）

> 编号：TASK-211-A · 所属：01 工程线（真跑后端/启动器）· 与 211-B 并列为本轮两份子任务。
> 背景：181-B 产出三台真跑启动器参数核对卡（mame-apple2/simh-pdp8/stella）。206-A 完成第二批 SIMH presmoke 适配（四台 --check-binary + 决策链）。本任务产出**第二批 SIMH 启动器参数核对卡 v2**：对 simh-hp2100、simh-nova、simh-altair-8800 三台逐项核对（启动参数/工作目录/键码注入/ROM 缺失提示/presmoke 实测），每项标 [已对齐]/[需核实]。**只改 01 目录，纯文档核对，不下载/不启动真实模拟器。**

## 1. 适用账号

01 执行账号（真跑后端/启动器）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\docs\realrun_launch_param_check.md` —— 三台真跑核对卡母本（§一~§三体例 + need_verify 现状）。
2. `D:\work\01\repo\01\gw\emulators\simh_hp2100.py`、`simh_nova.py`、`simh_altair_8800.py` —— 三台后端源码（核对对象）。
3. `D:\work\01\repo\01\scripts\realrun_smoke.py` —— 206-A 扩展的 SIMH_MATRIX 段（presmoke 实测口径）。
4. `D:\work\01\repo\01\slots\emulators\simh-hp2100|simh-nova|simh-altair-8800\manifest.json` —— 三份槽位（binary_hint/binary_env 口径）。
5. `D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md` —— 三台机型口径（只读）。
6. `D:\work\01\repo\01\scripts\verify_all.py` + `release_check.py` —— 回归口径。

## 3. 交付物（路径列表）

- [ ] **第二批 SIMH 启动器参数核对卡 v2**：在 `D:\work\01\repo\01\docs\realrun_launch_param_check.md` 新增 §七（或独立节），逐台三列核对表：启动参数（cmd 拼装/start.ini 骨架）、工作目录、键码/TTY 注入通道、ROM/介质缺失提示、presmoke 实测（check-binary rc/决策链）；每项标 [已对齐（代码口径）] 或 [需核实]（标出处，不臆造）。
- [ ] **need_verify 关联更新**：三台新槽位的待核项（start.ini 命令名/横幅/SAVE·LOAD 等）与既有 6 项续挂清单的关联标注。
- [ ] `D:\work\01\repo\01\docs\TASK-211-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不下载/不编译 SIMH 二进制；不启动真实模拟器进程；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. 门禁回归（预期全 PASS、rc=0；若 REF-02 有他线在制包缺口，如实记录并按 81-A 口径降级复跑）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0）：
   ```
   py -3.7 .\01\scripts\release_check.py
   ```
3. 核对卡自证：贴三台逐项状态计数（[已对齐] N 条 / [需核实] M 条）与关键行。
4. 完成报告贴「与任务书的漂移」（二进制名/命令名推定项 [需核实] 清单）。

## 5. 红线

- **不下载 / 不编译 / 不启动**任何 SIMH 二进制、模拟器进程；纯文档核对。
- **不臆造「已对齐」**：无源码行/实测支撑的项一律 [需核实]，标出处。
- **只改 01 目录**；不改 02/03/05 线。
- **禁低质产出**：逐台逐项有依据；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-211-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若后端结构与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
