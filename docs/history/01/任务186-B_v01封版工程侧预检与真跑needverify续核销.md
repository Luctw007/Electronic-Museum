# 任务 186-B（01 线）：v0.1 封版工程侧预检 + 三台真跑 need_verify 续核销

> 编号：TASK-186-B · 所属：01 工程线（验收/启动器）· 与 186-A 并列为本轮两份子任务。
> 背景：v0.1 只剩用户侧两步（① 放介质真跑三台；② 确认 RUN-07/RUN-08 修复），工程侧需在封版前做一次「可封版」自证。另 181-B 产出的《三台真跑启动器前置参数核对卡》遗留 need_verify 续清单（续核销 3 项、续挂 8 项：SIMH `start.ini` 命令名、MAME `boot.lua` 通道与 natkeyboard 键码、Stella 无头/抓帧开关与注入通道等），本轮把能静态核销的继续核销、不能的如实续挂并标注转交对象。**不下载、不携带任何 ROM/二进制，不 Popen 真实模拟器进程。**

## 1. 适用账号

01 执行账号（验收/启动器）。只改 `D:\work\01\` 目录；三台二进制与 03/05 线内容包只读不改。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\docs\realrun_launch_param_check.md` —— 181-B 产物，need_verify 续清单母本。
2. `D:\work\01\repo\01\docs\realrun_presmoke.md` —— 176-A 预启动检查 + need_verify 清单。
3. `D:\work\01\repo\01\docs\realrun_drill_v3.md` —— need_verify 总清单。
4. `D:\work\01\repo\01\scripts\realrun_launch_check.py` —— 181-B 免 ROM 核对脚本（可扩展）。
5. `D:\work\01\repo\01\scripts\release_check.py` —— 封版硬断言（本任务的核心验收工具）。
6. `D:\work\01\repo\01\scripts\launch_lib.py` / `launch_device.py` —— 启动链路（need_verify 核对对象）。
7. `D:\work\01\repo\01\gw\emulators\mame_apple2.py` / `simh_pdp8.py` / `stella.py` —— 三后端 `on_start`（need_verify 出处）。
8. `D:\work\01\repo\01\scripts\verify_all.py` —— 门禁回归口径。
9. 封版口径参照：`D:\work\04\repo\docs\design\66_*.md`（终检单，如存在）与 `D:\work\04\repo\docs\design\68_v0.1开源公告文案v2.md`（红黄绿口径）。

## 3. 交付物（路径列表）

- [ ] `D:\work\01\repo\01\docs\realrun_launch_param_check.md`（**改/续**）：把 need_verify 续清单逐项更新——能静态核销的标「已核销（本轮）+ 依据（源码行/实测输出）」，不能的标「续挂 + 转交对象（用户自备二进制实测 / 03 线 / 05 线）」，**不得臆造「就绪」结论**。
- [ ] `D:\work\01\repo\01\docs\v01_release_precheck.md`（**新增**）：v0.1 封版工程侧预检清单——逐项「可封版 / 阻塞」：release_check 硬断言、verify_all 门禁（含 catalog 修复后全绿）、三台真跑二进制就位、缺陷 RUN-01~06 closed + RUN-07/08 状态、图鉴/拆解/真跑三件套工程侧就绪，每项给证据或标「待用户侧」。
- [ ] `D:\work\01\repo\01\docs\TASK-186-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不接入真实帧/音频、不修 stella 运行库（转用户）、不改三后端骨架代码（只核对+记账）；RUN-07/RUN-08 缺陷本体由 06 线 debug 专员闭环，本任务只记录其状态。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + `$LASTEXITCODE`）

PowerShell 于 `D:\work\01\repo\01`：

1. 封版硬断言（预期 `汇总：硬断言 FAIL 0 处`、rc=0）：
   ```
   python .\scripts\release_check.py
   ```
2. 门禁回归（预期 catalog 修复后 **40/40 全绿**、rc=0）：
   ```
   python .\scripts\verify_all.py --daily --cache
   ```
3. 免 ROM 参数核对脚本回归（预期 FAIL 0、rc=0）：
   ```
   python .\scripts\realrun_launch_check.py
   ```
4. 三后端二进制自测（均 rc=0 并打印路径，证明「就位」）：
   ```
   python -m gw.emulators.mame_apple2 --check-binary
   python -m gw.emulators.simh_pdp8 --check-binary
   python -m gw.emulators.stella --check-binary
   ```

## 5. 红线

- **不下载**任何 ROM/卡带/盘镜像/二进制；**绝不 Popen 真实模拟器进程**；零联网。
- **不编造「可封版」**：每项封版结论必须有 release_check/verify_all/二进制自测的实测输出为证据，拿不准的标「待用户侧」。
- **只改 01 目录**（`docs/`）；三台二进制与 03/05 线内容包只读不改。
- **禁低质产出**：预检清单逐项可查证；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 260 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-186-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」（如实记录 need_verify 核销/续挂的最终结果、封版预检各项「可封版/阻塞/待用户侧」分布，并按第 5 章红线处理）。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、九份前置文件绝对路径、交付物条目与明确的「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 need_verify 项 / release_check 断言项与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
