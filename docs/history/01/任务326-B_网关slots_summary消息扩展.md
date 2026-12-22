# 任务 326-B（01 线）：网关 slots_summary 消息 + PROTOCOL 增量

> 编号：TASK-326-B · 所属：01 工程线 · 本轮 01 线共 20 个子任务（326-A~326-T）。
> 背景：网关已有 heartbeat/list_emulators/start_device 三类请求-应答；新增 slots_summary 聚合消息，供引擎/验收一键取全馆槽位部署态，替代多轮人工 --list 核对。

## 1. 适用账号
01 执行账号（网关/全馆功能）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\gw\gateway.py` —— `handle_msg` 分发与既有 ack 回复写法。
2. `D:\work\01\repo\01\gw\PROTOCOL.md` —— 消息条目格式。
3. `D:\work\01\repo\01\scripts\slot_loader.py` —— `slots_available()` 聚合视图。

## 3. 交付物（路径列表）
- [ ] 改 `D:\work\01\repo\01\gw\gateway.py`：`handle_msg` 新增 `slots_summary` 分支 → 回复 `slots_summary_ack`（slots run_status 汇总 + licenses 在位 + 完工包 ready/wip 计数，复用 `slot_loader.slots_available()` / `pkg_registry.discover_packages_full()`）。
- [ ] 改 `D:\work\01\repo\01\gw\PROTOCOL.md`：新增 `slots_summary` / `slots_summary_ack` 条目（字段表 + 示例）。
- [ ] `D:\work\01\repo\01\docs\TASK-326-B_完成报告.md`。

> 边界：不改既有消息语义、不改 `__version__`（0.2.0）与 `PROTOCOL_VERSION`（2）。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo\01`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. 消息往返自证：起网关（`py -3.7 D:\work\01\repo\01\gw\gateway.py --host 127.0.0.1 --port 17341`）后，发 `{"type":"slots_summary"}`，贴收到的 `slots_summary_ack` 回包 + 退出码 0，随后关网关。
3. 自证：贴 `PROTOCOL.md` 新增条目片段。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；slots_summary 数据以 `slots_available()`/`pkg_registry` 实际为准。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-326-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；若 ack 字段与预期不符，以仓库实际为准并在「漂移」节回写。
