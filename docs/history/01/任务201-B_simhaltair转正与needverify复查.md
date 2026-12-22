# 任务 201-B（01 线）：simh-altair-8800 后端转正 + need_verify 复查节更新

> 编号：TASK-201-B · 所属：01 工程线（网关/真跑后端/槽位）· 与 201-A 并列为本轮两份子任务。
> 背景：第二批定案表 v2 草案中 Altair 8800（第 2 台，178-A 已产包）为 Open SIMH 可编译机型。196-A 已建 `simh-altair-8800` 预留槽位（module=null）。本任务照同构把 **simh-altair-8800 转正**（新增 `simh_altair_8800.py` 骨架 + manifest module 更新），并顺带复查 need_verify 6 项分布（无新核销则如实续挂，不臆造就绪）。**只改 01 目录，纯骨架代码 + 登记。**

## 1. 适用账号

01 执行账号（网关/真跑后端/槽位）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\gw\emulators\simh_hp2100.py` —— 196-A 转正母本（本任务对齐此结构）。
2. `D:\work\01\repo\01\slots\emulators\simh-altair-8800\manifest.json` —— 196-A 已建的预留槽位（module=null）。
3. `D:\work\01\repo\01\docs\realrun_launch_param_check.md` —— need_verify 续挂 6 项母本（§四/§五，196-B 收口）。
4. `D:\work\01\repo\01\scripts\slot_loader.py` + `D:\work\01\repo\01\scripts\release_check.py` —— 槽位/断言回归口径。
5. `D:\work\01\repo\01\scripts\verify_all.py` —— 门禁回归。
6. `D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md` —— Altair 8800 机型口径（只读）。

## 3. 交付物（路径列表）

- [ ] **`simh-altair-8800` 后端转正**：新增 `D:\work\01\repo\01\gw\emulators\simh_altair_8800.py`，对齐 `simh_hp2100.py`（backend_type=simh、binary_env=`SIMH_ALTAIR_BIN`、`_write_script` 生成 start.ini；命令名/就绪横幅/TTY/快照全部标 [需核实]）。
- [ ] **槽位 manifest 更新**：`D:\work\01\repo\01\slots\emulators\simh-altair-8800\manifest.json` 的 `module` 改为真实后端模块名 `simh_altair_8800`，desc 去「预留」。
- [ ] **need_verify 复查**：`D:\work\01\repo\01\docs\realrun_launch_param_check.md` §五「本轮预检结论」更新为 201-B 版（6 项续挂状态复查；无新核销则如实记录，Stella 缺 DLL 保持续挂 + 191-B 绕行方案不删）。
- [ ] **登记回写**：`D:\work\01\repo\01\slots\README.md` 第二批 SIMH 槽位登记表更新 altair 状态（pdp8/hp2100/nova/altair 全部转正后，第二批 SIMH 槽位 4 台齐）。
- [ ] `D:\work\01\repo\01\docs\TASK-201-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不改 simh-nova（201-A 做）；不下载/不编译 SIMH 二进制；不启动真实模拟器；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. 门禁回归（预期全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 槽位登记自证：
   ```
   py -3.7 .\01\scripts\slot_loader.py --list
   ```
   预期：`simh-altair-8800` 显示真实后端。
3. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0）：
   ```
   py -3.7 .\01\scripts\release_check.py
   ```
4. need_verify 复查自证：贴 6 项续挂状态（核销/续挂逐一列明）。
5. 完成报告贴 manifest diff 与 `simh_altair_8800.py` 关键行。

## 5. 红线

- **不下载 / 不编译**任何 SIMH 二进制、ROM、介质镜像；不启动真实模拟器（presmoke 仅路径打印）。
- **不臆造「就绪」**：need_verify 无新核销就如实续挂，不得把「待核」写成「已就绪」。
- **不臆造 SIMH 语法**：命令名/横幅等无来源处标 [需核实]。
- **只改 01 目录**；不改 02/03/05 线。
- **禁低质产出**：转正字段齐；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 240 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-201-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、五条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若实现结构与 `simh_hp2100.py` 描述不一致，以 01 线仓库实际为准，并在完成报告「漂移」节回写。
