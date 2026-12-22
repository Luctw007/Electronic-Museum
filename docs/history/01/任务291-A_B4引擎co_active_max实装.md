# 任务 291-A（01 线）：B-4 co_active_max 引擎实装（按 282-A 需求卡）

> 编号：TASK-291-A · 所属：01 工程线 · 本轮 01 线共 20 个子任务（积分合计 2000 trae）。
> 背景：B-4 链条第二步——282-A 需求卡已出：引擎侧 co_active_max 未实装（grep 无命中）。本任务按需求卡实装：exhibit_host.gd 激活管理路径新增 `co_active_max` 字段。**只改 01 目录；静态交付，不上 Godot 实机。**

## 1. 适用账号
01 执行账号。只改 `D:\work\01\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\B4引擎实装需求卡_v1.md` —— 282-A 产物（字段定义/语义/挂载位置母本）。
2. `D:\work\01\repo\01\godot\scripts\exhibit_host.gd` —— 实装对象（max_running 现状 L40：@export_range(1,4) 默认 1）。
3. `D:\work\01\repo\01\docs\F4设备实例预算表_v1.md` —— B-04 占位行。
4. `D:\work\01\repo\01\scripts\gd_symbol_check.py` + `gd_naming_check.py` —— 符号自检。
5. `D:\work\01\repo\01\scripts\verify_all.py` + `release_check.py` —— 回归。

## 3. 交付物
- [ ] exhibit_host.gd 新增 `@export_range(1, 6) var co_active_max: int = 3`（snake_case，同屏激活上限），与 max_running（同厅运行配额）显式区分（注释写明语义）；激活管理路径接入该字段的静态判读点（当前激活计数 > co_active_max 时抑制新激活的口径）。
- [ ] 静态验收：gd 符号 MISS 0 / FAIL 0；实测仍标「待实测」（真跑实测按 272-B 口径，本任务不做）。
- [ ] `D:\work\01\repo\01\docs\TASK-291-A_完成报告.md`。

> 边界：不上 Godot 实机；不下载/不启动模拟器；不销账 B-4（待实测+回写规范）；不改 02/03/04/05 线。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\01\repo`：
1. `py -3.7 .\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
2. gd 自检 → MISS 0、FAIL 0，贴输出。
3. 实装自证：贴 co_active_max 字段与判读点关键行 diff + 「待实测」声明。
4. release_check → 硬断言 FAIL 0 处、rc=0。

## 5. 红线
不上实机；不下载/不启动二进制、模拟器；不臆造「已实测」；只改 01 目录；完成报告 500–600 字（不含日志块）；不含 git 条款。

## 6. 积分预算上限
≤ 100 积分（本轮 01 线共 20 个子任务，合计 2000 trae）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-291-A_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、五份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
