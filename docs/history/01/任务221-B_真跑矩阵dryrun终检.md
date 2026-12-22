# 任务 221-B（01 线）：真跑矩阵 dry-run 终检 + need_verify 分布终版（第二批收官后）

> 编号：TASK-221-B · 所属：01 工程线（真跑矩阵/预检）· 与 221-A 并列为本轮两份子任务。
> 背景：第二批 11 台产包收官；第二批 SIMH 四台后端骨架 + presmoke + 启动器适配均已就绪（206-A/211-A/216-B）；need_verify 核销 5 / 续挂 6 长期未变。本任务做**真跑矩阵 dry-run 终检**（三台真跑 + 第二批 SIMH 四台的 dry-run 全链复测）并产出 **need_verify 分布终版**。**只改 01 目录，dry-run 不启动真实模拟器进程。**

## 1. 适用账号

01 执行账号（真跑矩阵/预检）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\scripts\realrun_smoke.py` —— presmoke 入口（SIMH_MATRIX 段）。
2. `D:\work\01\repo\01\scripts\launch_lib.py` —— 决策链（dry-run 口径）。
3. `D:\work\01\repo\01\docs\realrun_launch_param_check.md` —— 核对卡（§一~§七现状）。
4. `D:\work\01\repo\01\docs\realrun_drill_v3.md` —— 真跑矩阵预检母本。
5. `D:\work\01\repo\01\docs\TASK-216-B_完成报告.md` —— 启动器适配结论（无需改码）。
6. `D:\work\01\repo\01\scripts\verify_all.py` + `release_check.py` —— 回归口径。

## 3. 交付物（路径列表）

- [ ] **dry-run 终检**：三台真跑（mame-apple2/simh-pdp8/stella）+ 第二批 SIMH 四台（hp2100/nova/altair-8800 + pdp8）逐台 `launch_device --dry-run` / `--check-binary` 全链复测，贴逐台输出与 rc。
- [ ] **need_verify 终版**：`D:\work\01\repo\01\docs\realrun_launch_param_check.md` §五 更新为「终版」：核销 5 / 续挂 6 分布定稿 + 第二批 SIMH 待核项（start.ini 命令名/横幅/SAVE·LOAD 3×4 项）合并口径 + 用户侧待办（放介质/补 DLL/编译 SIMH 二进制）清单。
- [ ] `D:\work\01\repo\01\docs\TASK-221-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不下载/不编译/不启动真实模拟器进程（dry-run 仅决策链断言）；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. hard 门禁回归（如实记录；镜像 stale 则按 81-A 降级复跑并贴两种口径）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. dry-run 七台自证：逐台贴输出 + rc（三台真跑 + 四台 SIMH）。
3. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0）：
   ```
   py -3.7 .\01\scripts\release_check.py
   ```
4. 完成报告贴「与任务书的漂移」（need_verify 终版分布）。

## 5. 红线

- **不下载 / 不编译 / 不启动**真实模拟器进程；dry-run 仅决策链断言。
- **不臆造「就绪」**：待核项如实续挂，用户侧待办如实列明。
- **只改 01 目录**；不改 02/03/05 线。
- **禁低质产出**：七台逐台有输出；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-221-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若矩阵结构与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
