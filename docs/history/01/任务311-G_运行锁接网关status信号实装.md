# 任务 311-G（01 线）：引擎续 · 运行锁接网关 status 信号实装

> 编号：TASK-311-G · 所属：01 工程线 · 本轮 01 线共 20 个子任务（311-A~311-T）。
> 背景：depth_model §6 #4「运行锁」现状为占位接入点（explode_controller.gd 已有 `_device_running` 状态与 `set_device_running()`，`_set_state` 进入 EXPLODED 时判锁拒绝）。本任务补齐接线：gateway_client.gd 收到网关 `status(state=running/stopped/degraded)` 时驱动 ExplodeController 运行锁。只改 01 目录，静态实装不实机（真跑待 46 线 launch 后验）。

## 1. 适用账号
01 执行账号（引擎/全馆功能）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\docs\depth_model.md` —— §6 #4 运行锁差距 + §4 状态机。
2. `D:\work\01\repo\01\godot\scripts\explode_controller.gd` —— `_device_running`/`set_device_running()`/`_set_state` 锁判定现状。
3. `D:\work\01\repo\01\godot\scripts\gateway_client.gd` —— `_handle_line` 中 `status` 消息分支现状。

## 3. 交付物（路径列表）
- [ ] `D:\work\01\repo\01\godot\scripts\gateway_client.gd` 修改：`_handle_line` 的 `status` 分支解析 `data.state`，`running` 时通知 ExplodeController `set_device_running(true)`、`stopped/degraded` 时 `set_device_running(false)`（经 `get_node_or_null` 取 ExplodeController，null 时静默，不崩）。
- [ ] `D:\work\01\repo\01\godot\scripts\explode_controller.gd` 修改（如需）：补充注释标明运行锁由 gateway_client 状态驱动；不改锁判定逻辑。
- [ ] `D:\work\01\repo\01\docs\TASK-311-G_完成报告.md`。

> 边界：只静态接线，不实机（真跑待 46 线 launch 后验）；不改 02/03/04/05 线。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\gd_symbol_check.py` + `py -3.7 D:\work\01\repo\01\scripts\gd_naming_check.py` → MISS 0 / FAIL 0，贴输出。
3. 实装自证：贴 gateway_client.gd status 分支关键行 + explode_controller.gd `set_device_running` 现状行 + funcs/signals 计数。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；status 语义以网关 PROTOCOL 为准，不臆造。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-311-G_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
