# 任务 326-H（01 线）：运行锁 status device_id 过滤防御

> 编号：TASK-326-H · 所属：01 工程线 · 本轮 01 线共 20 个子任务（326-A~326-T）。
> 背景：321-L 复核运行锁接线完整；本轮补一处静态防御缺口——`_handle_status` 未按 device_id 过滤，多设备 status 广播会串扰运行锁，需加过滤（真跑面仍待 46 线 launch）。

## 1. 适用账号
01 执行账号（引擎）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\godot\scripts\gateway_client.gd` —— `_handle_status`（第 201-206 行）与 `DEVICE_ID`。
2. `D:\work\01\repo\01\docs\运行锁真跑联调就绪复核卡_v1.md` —— 321-L 判定口径。

## 3. 交付物（路径列表）
- [ ] 改 `D:\work\01\repo\01\godot\scripts\gateway_client.gd`：`_handle_status` 增加 device_id 过滤——仅当 `data.device_id` 为空或 == `DEVICE_ID` 时驱动 `set_device_running`，多设备 status 不串扰；节点/方法缺失仍静默（不崩）；真跑面待 46 线 launch。
- [ ] `D:\work\01\repo\01\docs\TASK-326-H_完成报告.md`。

> 边界：不改 explode_controller.gd/player.gd、不改运行锁判定语义（running→true，其余→false）。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo\01`：
1. `py -3.7 D:\work\01\repo\01\scripts\gd_symbol_check.py` → 贴 gateway_client.gd 行 + 汇总 `MISS 0` + `SYM_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\gd_naming_check.py` → `FAIL 0` + `NAM_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；过滤条件以 gateway_client.gd 现有 status 广播字段为准。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-326-H_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、两份前置、交付物与边界、三条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；若 status 广播未带 device_id 以仓库实际为准并在「漂移」节回写。
