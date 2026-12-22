# 任务 311-I（01 线）：引擎续 · explode_controller 状态复位一致性加固

> 编号：TASK-311-I · 所属：01 工程线 · 本轮 01 线共 20 个子任务（311-A~311-T）。
> 背景：306-G~K 新增 `_subtree_base`/`_rep_highlight`/`_breadcrumb` 等状态，复位点分散在 `_on_device_loaded`/`set_close`/`exit_subtree`/`_set_state`。本任务做一致性加固：核对所有状态在各复位路径是否全覆盖、无残留、无重复写 transform。只改 01 目录，静态加固不实机。

## 1. 适用账号
01 执行账号（引擎/全馆功能）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\godot\scripts\explode_controller.gd` —— 各状态字段 + 复位点现状。
2. `D:\work\01\repo\01\docs\depth_model.md` —— §4 状态机层进 + §6 #2/#6/#7/#8 状态语义。
3. `D:\work\01\repo\01\scripts\gd_symbol_check.py` —— 静态自检脚本。

## 3. 交付物（路径列表）
- [ ] `D:\work\01\repo\01\godot\scripts\explode_controller.gd` 修改：产出「复位矩阵」成文（状态 × 复位点 是否覆盖），据矩阵补齐遗漏（如 `_on_device_loaded`/`exit_subtree`/`set_close` 对 `_subtree_focus`/`_rep_focus`/`_subtree_base`/`_rep_highlight`/`_breadcrumb`/`_device_running` 的复位一致性）；不改 transform 语义、不新增形变。
- [ ] `D:\work\01\repo\01\docs\TASK-311-I_完成报告.md`。

> 边界：只改 explode_controller.gd；不实机；不改 02/03/04/05 线；复位以现有 `_base_transform`/`_set_state` 语义为准。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\gd_symbol_check.py` + `py -3.7 D:\work\01\repo\01\scripts\gd_naming_check.py` → MISS 0 / FAIL 0，贴输出。
3. 实装自证：贴复位矩阵结论 + 补齐遗漏点关键行 + funcs 计数。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；复位语义以 depth_model §4 为准，不臆造。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-311-I_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
