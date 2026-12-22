# 任务 306-P（01 线）：第三批产包 · 四台 manifest 预登记核对卡 v1（清单级不落地）

> 编号：TASK-306-P · 所属：01 工程线 · 本轮 01 线共 20 个子任务（306-A~306-T）。
> 背景：306-O 已出第三批槽位登记方案（映射 + 字段模板）。本任务做「四台 manifest 预登记核对卡」：逐台核对 slot_id/backend_type/module（预留 null）/device_class/media_classes/binary_hint 现状，清单级引用、不建 manifest（等用户点头后落地）。只改 01 目录。

## 1. 适用账号
01 执行账号（引擎/全馆功能）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\docs\第三批槽位登记方案卡_v1.md` —— 306-O 产物（映射 + 字段模板，若已出）。
2. `D:\work\01\repo\01\docs\F8F13真跑二进制前置核对_v1.md` —— 301-O 产物（四台二进制来源）。
3. `D:\work\01\repo\01\scripts\slot_loader.py` —— 字段契约 + slots/emulators 现状扫描。

## 3. 交付物（路径列表）
- [ ] `D:\work\01\repo\01\docs\第三批manifest预登记核对卡_v1.md`（≥1200 字节）：①四台逐台核对表（slot_id/backend_type/module=null 预留/device_class/media_classes/binary_hint 标需核实，各列现状+结论）；②登记触发条件（用户点头产包 + 二进制来源核实）；③声明「清单级引用，不建 manifest」。
- [ ] `D:\work\01\repo\01\docs\TASK-306-P_完成报告.md`。

> 边界：不建 manifest、不改 slot_loader/release_check；不下载/不编译二进制（标需核实）；不改 02/03/04/05 线。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\slot_loader.py --list` → 复跑槽位表（确认四台仍未建 manifest）、rc=0，贴输出。
3. 核对卡自证：贴字节数（>1200）+ 四台逐台核对表 + 「不建 manifest」声明。

## 5. 红线
- 不下载/不编译 ROM/二进制、模拟器（仅清单级引用，标需核实）；不编造史实；字段以 slot_loader 契约为准，不臆造。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-306-P_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、三条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
