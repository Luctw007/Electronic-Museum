# 任务 326-F（01 线）：网关 --healthcheck 自检 + verify_all 挂载

> 编号：TASK-326-F · 所属：01 工程线 · 本轮 01 线共 20 个子任务（326-A~326-T）。
> 背景：网关当前无「起即自检即退」的轻量健康探针；新增 --healthcheck 并挂入 verify_all --daily 步集，使每轮门禁都覆盖网关可起停这一基础健康项。

## 1. 适用账号
01 执行账号（网关/验收）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\gw\gateway.py` —— `main()` 参数解析与启动流程。
2. `D:\work\01\repo\01\scripts\verify_all.py` —— `--daily` 步集组装（step_defs/selected）。

## 3. 交付物（路径列表）
- [ ] 改 `D:\work\01\repo\01\gw\gateway.py`：新增 `--healthcheck` 参数——起即自检（打印版本/协议/槽位数/完工包数）后返回 rc=0，异常返回 1（不起服务器长驻）。
- [ ] 改 `D:\work\01\repo\01\scripts\verify_all.py`：`--daily` 步集新增 `gw_health` 步（`gw/gateway.py --healthcheck`），失败判 FAIL。
- [ ] `D:\work\01\repo\01\docs\TASK-326-F_完成报告.md`。

> 边界：不改 R1~R5 判定、不改网关既有消息语义；--healthcheck 只读不写。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo\01`：
1. `py -3.7 D:\work\01\repo\01\gw\gateway.py --healthcheck` → 贴自检行 + `rc=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 步数较 326 前 +1、全 PASS，贴汇总 `N/N 通过` + `VERIFY_RC=0`。
3. 自证：贴 gw_health 步的 PASS 行。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；自检数字以 `slots_available()`/`pkg_registry` 实际为准。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-326-F_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、两份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；若步集组装方式有异以仓库实际为准并在「漂移」节回写。
