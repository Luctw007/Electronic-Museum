# 任务 196-A（01 线）：第二批 SIMH 真跑矩阵后端接入（simh-hp2100 转正 + simh-nova/simh-altair-8800 预留）

> 编号：TASK-196-A · 所属：01 工程线（网关/真跑后端/槽位）· 与 196-B 并列为本轮两份子任务。
> 背景：第二批定案表 v2 草案明确第二批 Open SIMH 可编译机型 = Altair 8800（第 2 台，178-A 已产包）、Data General Nova（第 3 台，183-A 已产包）、HP 2100（第 4 台，188-A 已产包）。191-B 已为 `simh-hp2100` 建好预留槽位（`module: null`）。本任务把 `simh-hp2100` 从「预留」接入真实后端模块（对齐 `simh_pdp8.py` 同构），并为 `simh-nova`、`simh-altair-8800` 建立预留槽位。**只改 01 目录，纯骨架代码 + 登记，不下载/不编译任何 SIMH 二进制。**

## 1. 适用账号

01 执行账号（网关/真跑后端/槽位）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\gw\emulators\simh_pdp8.py` —— 后端母本（对齐此结构）。
2. `D:\work\01\repo\01\slots\emulators\simh-hp2100\manifest.json` —— 191-B 已建的预留槽位（module=null）。
3. `D:\work\01\repo\01\slots\emulators\simh-pdp8\manifest.json` —— 已就绪槽位母本（backend_type/module/binary_env/media_classes 口径）。
4. `D:\work\01\repo\01\scripts\slot_loader.py` —— 槽位登记/后端映射逻辑（191-A 已扩展 manifest 显式 module 支持）。
5. `D:\work\01\repo\01\scripts\verify_all.py` + `D:\work\01\repo\01\scripts\release_check.py` —— 回归口径。
6. `D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md` —— 三台 SIMH 机型与目录 id（只读）。

## 3. 交付物（路径列表）

- [ ] **`simh-hp2100` 后端转正**：新增 `D:\work\01\repo\01\gw\emulators\simh_hp2100.py`，对齐 `simh_pdp8.py`（backend_type=simh、binary_env=`SIMH_HP2100_BIN`、`_write_script` 生成 start.ini；start.ini 内命令名/语法**标 [需核实]**，不臆造）。
- [ ] **槽位 manifest 更新**：`D:\work\01\repo\01\slots\emulators\simh-hp2100\manifest.json` 的 `module` 从 `null` 改为真实后端模块名 `simh_hp2100`（与 `simh_pdp8` 同构），desc 同步去掉「reserved 预留」表述。
- [ ] **新增两个预留槽位**（module=null 预留，不下发二进制、不声称可玩）：
  - `D:\work\01\repo\01\slots\emulators\simh-nova\manifest.json`（backend_type=simh、`module: null`、binary_env=`SIMH_NOVA_BIN`、media_classes 以定案表/研究卡口径为准）
  - `D:\work\01\repo\01\slots\emulators\simh-altair-8800\manifest.json`（backend_type=simh、`module: null`、binary_env=`SIMH_ALTAIR_BIN`、media_classes 同上）
- [ ] **登记回写**：`D:\work\01\repo\01\slots\README.md` 补三台第二批 SIMH 槽位条目（转正 1 + 预留 2），`slot_loader.py` 若需注册后端映射则一并改（以仓库实际为准）。
- [ ] `D:\work\01\repo\01\docs\TASK-196-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不写 simh-nova/simh-altair-8800 的真实后端（只预留槽位）；不下载/不编译 SIMH 二进制；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. 门禁回归（预期全 PASS、rc=0，当前基线 41/41）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 槽位登记自证（贴关键行）：
   ```
   py -3.7 .\01\scripts\slot_loader.py --list
   ```
   预期：`simh-hp2100` 显示真实后端（不再「reserved 预留」）；`simh-nova`、`simh-altair-8800` 显示「预留」。
3. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0）：
   ```
   py -3.7 .\01\scripts\release_check.py
   ```
4. 完成报告贴后端转正/预留的 manifest 关键字段 diff（module / binary_env / media_classes）与 `simh_hp2100.py` 关键行。

## 5. 红线

- **不下载 / 不编译**任何 SIMH 二进制、ROM、介质镜像（后端骨架 + 槽位预留，二进制由用户侧自行编译放入 `third_party\`）。
- **不编造史实 / 不臆造 SIMH 语法**：start.ini 命令名、media_classes、binary_env 无可靠来源处一律标 [需核实]。
- **只改 01 目录**；不改 02 线规范、不改 03/05 线内容包。
- **不声称可玩**：simh-nova / simh-altair-8800 为预留态，desc 必须显式「后端模块未实现（预留槽位）」，与 191-B 口径一致。
- **禁低质产出**：每台后端/槽位字段齐、来源可查；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 240 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-196-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」（如实记录后端转正/预留的实际文件与 manifest 字段）。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若后端/槽位实现结构与 `simh_pdp8.py` 描述不一致，以 01 线仓库实际为准，并在完成报告「漂移」节回写。
