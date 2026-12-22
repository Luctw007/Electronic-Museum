# 任务 316-J（01 线）：第三批四台 slot_loader 注册执行卡（311-K 第②步，用户点头后）

> 编号：TASK-316-J · 所属：01 工程线 · 本轮 01 线共 20 个子任务（316-A~316-T）。
> 背景：311-K 第②步要求 BACKEND_TYPE_MODULE 增四映射（hercules/openmsx/minivmac/86box → None 预留），使四台 manifest 经 resolve_entry 注册为预留槽位。本任务执行该步：改 slot_loader.py 增四映射，四台 run_status=missing（预留，合法）。**前置为 316-I 完成（四份 manifest 已建）；未建则暂停回写漂移。** 不下载二进制。

## 1. 适用账号
01 执行账号（引擎/全馆功能）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\scripts\slot_loader.py` —— `BACKEND_TYPE_MODULE` 常量 + `resolve_entry` 契约。
2. `D:\work\01\repo\01\docs\第三批槽位落地预案卡_v1.md` —— 311-K 产物（第②步落点）。
3. `D:\work\01\repo\01\docs\第三批槽位登记方案卡_v1.md` —— 306-O 产物（四台 module 映射）。

## 3. 交付物（路径列表）
- [ ] `D:\work\01\repo\01\scripts\slot_loader.py` 修改：`BACKEND_TYPE_MODULE` 增四映射（`hercules→None`、`openmsx→None`、`minivmac→None`、`86box→None`，module 值 None=预留）；不改 resolve_entry 契约、不改其它槽位。
- [ ] `D:\work\01\repo\01\docs\TASK-316-J_完成报告.md`。

> 边界：只改 slot_loader.py；module 保持 None 预留（不臆造后端模块）；不下载/不编译二进制；不改 release_check.py。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\slot_loader.py --list` → 贴四台「后端模块预留」行 + `SLOT_RC=0`。
3. 实装自证：贴 `BACKEND_TYPE_MODULE` 四映射关键行 + 四台 --list 现状行。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；映射以 306-O §① 为准，module 值不臆造为真实模块。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-316-J_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；若 316-I 未完成则暂停并在「漂移」节回写。
