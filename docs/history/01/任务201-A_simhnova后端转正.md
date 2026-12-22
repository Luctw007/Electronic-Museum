# 任务 201-A（01 线）：simh-nova 后端转正（第二批 SIMH 真跑矩阵推进）

> 编号：TASK-201-A · 所属：01 工程线（网关/真跑后端/槽位）· 与 201-B 并列为本轮两份子任务。
> 背景：第二批定案表 v2 草案中 Data General Nova（第 3 台，183-A 已产包）为 Open SIMH 可编译机型。196-A 已建 `simh-nova` 预留槽位（module=null），并把 `simh-hp2100` 从预留转正（`simh_hp2100.py` 骨架）。本任务照同构把 **simh-nova 转正**：新增 `simh_nova.py` 后端骨架 + manifest module 更新。**只改 01 目录，纯骨架代码 + 登记，不下载/不编译任何 SIMH 二进制。**

## 1. 适用账号

01 执行账号（网关/真跑后端/槽位）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\gw\emulators\simh_hp2100.py` —— 196-A 转正母本（本任务对齐此结构）。
2. `D:\work\01\repo\01\gw\emulators\simh_pdp8.py` —— 后端总母本。
3. `D:\work\01\repo\01\slots\emulators\simh-nova\manifest.json` —— 196-A 已建的预留槽位（module=null）。
4. `D:\work\01\repo\01\scripts\slot_loader.py` —— 槽位登记/后端映射逻辑。
5. `D:\work\01\repo\01\scripts\verify_all.py` + `D:\work\01\repo\01\scripts\release_check.py` —— 回归口径（196-B 已把第二批槽位纳入 R2 断言）。
6. `D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md` —— Nova 机型口径（只读）。

## 3. 交付物（路径列表）

- [ ] **`simh-nova` 后端转正**：新增 `D:\work\01\repo\01\gw\emulators\simh_nova.py`，对齐 `simh_hp2100.py`（backend_type=simh、binary_env=`SIMH_NOVA_BIN`、`_write_script` 生成 start.ini；start.ini 内命令名/语法、就绪横幅、TTY 注入/快照 SAVE·LOAD **全部标 [需核实]**，不臆造）。
- [ ] **槽位 manifest 更新**：`D:\work\01\repo\01\slots\emulators\simh-nova\manifest.json` 的 `module` 从 `null` 改为真实后端模块名 `simh_nova`，desc 去「reserved 预留」改为「后端骨架已接，与 simh-pdp8 同构」。
- [ ] **登记回写**：`D:\work\01\repo\01\slots\README.md` 第二批 SIMH 槽位登记表更新 nova 状态（pdp8 已接 / hp2100 转正 / nova 转正 / altair 预留）。
- [ ] `D:\work\01\repo\01\docs\TASK-201-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不改 simh-altair-8800（201-B 做）；不下载/不编译 SIMH 二进制；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. 门禁回归（预期全 PASS、rc=0；若 cdc-6600/univac-1 已镜像则步数更多，以实际为准）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 槽位登记自证（贴关键行）：
   ```
   py -3.7 .\01\scripts\slot_loader.py --list
   ```
   预期：`simh-nova` 显示真实后端（不再「预留」）。
3. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0；nova 转正后 R2 行 run_status=dry-run）：
   ```
   py -3.7 .\01\scripts\release_check.py
   ```
4. 完成报告贴 manifest 关键字段 diff 与 `simh_nova.py` 关键行。

## 5. 红线

- **不下载 / 不编译**任何 SIMH 二进制、ROM、介质镜像（后端骨架 + 登记，二进制由用户侧自行编译放入 `third_party\`）。
- **不臆造 SIMH 语法**：start.ini 命令名、就绪横幅、media_classes、binary_env 无可靠来源处一律标 [需核实]。
- **只改 01 目录**；不改 02 线规范、不改 03/05 线内容包。
- **禁低质产出**：转正字段齐、来源可查；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 240 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-201-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若实现结构与 `simh_hp2100.py` 描述不一致，以 01 线仓库实际为准，并在完成报告「漂移」节回写。
