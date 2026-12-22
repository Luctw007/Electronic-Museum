# 任务 311-L（01 线）：第二批 SIMH 三槽转 live 预检卡 v1

> 编号：TASK-311-L · 所属：01 工程线 · 本轮 01 线共 20 个子任务（311-A~311-T）。
> 背景：196-B 已把第二批 SIMH 三槽（simh-hp2100/simh-nova/simh-altair-8800）纳入 R2（预留态 missing 合法、转正后 live/dry-run），当前三槽 dry-run（有后端模块缺二进制）。本任务产出转 live 预检：二进制就位核对清单 + 转 live 后 R2 断言口径。只改 01 目录，纯文档，**不下载/不代编译二进制**。

## 1. 适用账号
01 执行账号（引擎/全馆功能）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\docs\F8F13真跑二进制前置核对_v1.md` —— 301-O 产物（二进制前置清单）。
2. `D:\work\01\repo\01\scripts\slot_loader.py` —— run_status 判定（live/dry-run/missing）。
3. `D:\work\01\repo\01\scripts\release_check.py` —— R2 第二批三槽判定口径（196-B）。

## 3. 交付物（路径列表）
- [ ] `D:\work\01\repo\01\docs\第二批SIMH转live预检卡_v1.md`（≥1200 字节）：①三槽逐台转 live 核对表（slot_id / 当前 run_status / 二进制就位待办 / 转 live 后 R2 口径）；②转 live 判定（二进制就位即 live，仍缺则保持 dry-run）；③用户动作清单（编译/放置二进制，01 线不代做）；④声明「不下载、不代编译二进制」。
- [ ] `D:\work\01\repo\01\docs\TASK-311-L_完成报告.md`。

> 边界：不下载/不放置二进制、不改 slot_loader/release_check、不实机、不改 02/03/04/05 线。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\slot_loader.py --list` → 贴三槽 dry-run/MISSING 现状 + `SLOT_RC=0`。
3. 预检卡自证：贴字节数（>1200）+ 三槽核对表 + 「不下载不代编译」声明。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；run_status 以 slot_loader 实际输出为准，不臆造「已就位」。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-311-L_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
