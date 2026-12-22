# 任务 326-L（01 线）：release_check R6 收口卡（承接 326-A 落地自检）

> 编号：TASK-326-L · 所属：01 工程线 · 本轮 01 线共 20 个子任务（326-A~326-T）。
> 背景：326-A 在 release_check 新增 R6 槽位健康汇总断言（信息级，只打印不计 rc，main() 中 check_r5f 之后调用）；本卡对 R6 落地做收口验证，确认计数口径、第三批四台提示、完工包计数与 R1~R5 判定零冲突。

## 1. 适用账号
01 执行账号（验收/门禁）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\scripts\release_check.py` —— `check_r6()` 与 `main()` 调用序。
2. `D:\work\01\repo\01\scripts\slot_loader.py` —— `slots_available()` run_status 判定。

## 3. 交付物（路径列表）
- [ ] `D:\work\01\repo\01\docs\release_check_R6收口卡_v1.md`（≥1200 字节）：①R6 逐项断言核对表（live/dry-run/missing 各计数、第三批四台未建提示、完工包 ready/wip 计数，各列：项/预期口径/复跑输出/判定）；②结论（R6 恒信息级不计 rc、R1~R5 判定零改动）；③与 326-A 任务书漂移核对。
- [ ] `D:\work\01\repo\01\docs\TASK-326-L_完成报告.md`。

> 边界：不改 R1~R5、不置 R5_HARD、不把 R6 升级为硬断言；纯收口核对。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo\01`：
1. `py -3.7 D:\work\01\repo\01\scripts\release_check.py` → R6 [INFO] 行 + 汇总 `硬断言 FAIL 0 处 → rc=0`，贴 R6 行 + 汇总行。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
3. 自证：贴 R6 三计数（live/dry-run/missing）+ 第三批四台提示 + ready/wip 数。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；R6 计数以 `slots_available()`/`pkg_registry` 实际为准，不臆造。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-326-L_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、两份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；若 R6 输出与预期不一致以仓库实际为准并在「漂移」节回写。
