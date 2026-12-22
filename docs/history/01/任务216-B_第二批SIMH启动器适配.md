# 任务 216-B（01 线）：第二批 SIMH 真跑矩阵启动器适配（launch_device 支持四台 SIMH）

> 编号：TASK-216-B · 所属：01 工程线（真跑启动器）· 与 216-A 并列为本轮两份子任务。
> 背景：第二批 SIMH 四台（pdp8/hp2100/nova/altair-8800）后端骨架与槽位全部就绪（201-A/B 转正），presmoke 已适配（206-A）。本任务把**启动器族（launch_lib.py / launch_*.py）适配第二批 SIMH 槽位**：`launch_device` 支持 simh-hp2100/nova/altair-8800（dry-run 口径，不启动真实进程），对齐 simh-pdp8 既有路径。**只改 01 目录，纯骨架适配，不下载/不启动模拟器。**

## 1. 适用账号

01 执行账号（真跑启动器）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\scripts\launch_lib.py` —— 启动器库（适配对象）。
2. `D:\work\01\repo\01\gw\emulators\simh_hp2100.py`、`simh_nova.py`、`simh_altair_8800.py` —— 三台后端（决策链口径）。
3. `D:\work\01\repo\01\slots\emulators\simh-hp2100|simh-nova|simh-altair-8800\manifest.json` —— 槽位口径。
4. `D:\work\01\repo\01\scripts\realrun_smoke.py` —— 206-A SIMH_MATRIX 段（dry-run 口径参照）。
5. `D:\work\01\repo\01\docs\realrun_launch_param_check.md` —— 211-A §七 核对卡（参数口径）。
6. `D:\work\01\repo\01\scripts\verify_all.py` + `release_check.py` —— 回归口径。

## 3. 交付物（路径列表）

- [ ] **launch_device 适配**：`D:\work\01\repo\01\scripts\launch_lib.py`（或仓库实际的启动器族）支持第二批 SIMH 槽位 `simh-hp2100 / simh-nova / simh-altair-8800` 的 `launch_device --dry-run`：决策链「二进制未就位 → EMULATOR_BINARY_MISSING + doctor 指引」与 simh-pdp8 同构；缺失提示指向 `third_party/simh/<target>` 与 `SIMH_*_BIN`。
- [ ] **启动器登记回写**：`D:\work\01\repo\01\slots\README.md`（或 launch 文档）补三台新槽位的 launch_device 支持说明。
- [ ] `D:\work\01\repo\01\docs\TASK-216-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不下载/不编译 SIMH 二进制；不启动真实模拟器（仅 dry-run 决策链断言）；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. hard 门禁回归（预期全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. launch_device dry-run 三台自证：逐台贴输出（缺失提示 + rc）。
3. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0）：
   ```
   py -3.7 .\01\scripts\release_check.py
   ```
4. 完成报告贴「与任务书的漂移」（二进制名推定项 [需核实] 清单）。

## 5. 红线

- **不下载 / 不编译 / 不启动**任何 SIMH 二进制、模拟器进程；dry-run 仅决策链断言。
- **不臆造「就绪」**：三台均为「骨架已接、二进制待用户侧编译」。
- **只改 01 目录**；不改 02/03/05 线。
- **禁低质产出**：逐台有输出证据；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-216-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若启动器结构与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
