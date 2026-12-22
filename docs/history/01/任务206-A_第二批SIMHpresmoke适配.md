# 任务 206-A（01 线）：第二批 SIMH presmoke 适配（四台 SIMH 槽位 dry-run 预检）

> 编号：TASK-206-A · 所属：01 工程线（真跑后端/预检）· 与 206-B 并列为本轮两份子任务。
> 背景：第二批 SIMH 槽位四台（simh-pdp8 已接 / simh-hp2100、simh-nova、simh-altair-8800 均已转正骨架）齐备，但用户侧尚未编译对应 SIMH 二进制。本任务为四台 SIMH 槽位做 **presmoke 适配**：`--check-binary` 路径打印 + 决策链缺失提示 + dry-run 预检，**不下载/不编译/不启动真实模拟器进程**。只改 01 目录。

## 1. 适用账号

01 执行账号（真跑后端/预检）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\gw\emulators\simh_pdp8.py`、`simh_hp2100.py`、`simh_nova.py`、`simh_altair_8800.py` —— 四台后端现状（presmoke 适配对象）。
2. `D:\work\01\repo\01\scripts\realrun_presmoke.py` —— presmoke 脚本（本任务适配对象，若为它处则按仓库实际）。
3. `D:\work\01\repo\01\docs\realrun_drill_v3.md` —— 真跑矩阵预检母本。
4. `D:\work\01\repo\01\docs\realrun_launch_param_check.md` —— need_verify 续挂 6 项现状（201-B 复查版）。
5. `D:\work\01\repo\01\slots\emulators\` —— 四台 SIMH 槽位 manifest（binary_env 口径）。
6. `D:\work\01\repo\01\scripts\verify_all.py` + `release_check.py` —— 回归口径。

## 3. 交付物（路径列表）

- [ ] **presmoke 适配**：`D:\work\01\repo\01\scripts\realrun_presmoke.py`（或仓库实际的 presmoke 入口）扩展覆盖四台 SIMH 槽位：逐台 `--check-binary` 路径打印（预期缺失 rc=2 或等价提示，指向 `third_party\simh\<target>` 与 `SIMH_*_BIN` 环境变量）、决策链缺失态文案核对（EMULATOR_BINARY_MISSING + 用户自备提示）。
- [ ] **预检登记**：`D:\work\01\repo\01\docs\realrun_launch_param_check.md` §五 补「第二批 SIMH presmoke 适配结论」节（四台 check-binary 结果、二进制名 [需核实] 清单）。
- [ ] `D:\work\01\repo\01\docs\TASK-206-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不下载/不编译 SIMH 二进制；不启动真实模拟器进程；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. 门禁回归（预期全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. presmoke 四台适配自证：贴四台 `--check-binary` 输出（路径打印 + rc）与决策链缺失态文案。
3. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0）：
   ```
   py -3.7 .\01\scripts\release_check.py
   ```
4. 完成报告贴「与任务书的漂移」（二进制名推定项 [需核实] 清单）。

## 5. 红线

- **不下载 / 不编译**任何 SIMH 二进制、ROM、介质镜像；不启动真实模拟器（presmoke 仅路径打印）。
- **不臆造「就绪」**：四台均为「骨架已接、二进制待用户侧编译」，presmoke 结论如实标注。
- **只改 01 目录**；不改 02/03/05 线。
- **禁低质产出**：四台逐台有输出证据；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-206-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 presmoke 入口与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
