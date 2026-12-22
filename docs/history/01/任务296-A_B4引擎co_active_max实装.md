# 任务 296-A（01 线）：B-4 co_active_max 引擎实装（按 282-A 需求卡）

> 编号：TASK-296-A · 所属：01 工程线（引擎/全馆功能）· 与 296-B 并列为本轮两份子任务。
> 背景：B-4 链条第二步——282-A 需求卡已出（co_active_max 引擎侧未实装：grep 无命中，仅规范层默认 3 + 脚本占位）。本任务按需求卡实装：exhibit_host.gd 激活管理路径新增 `co_active_max` 字段，与 max_running（同厅运行配额，默认 1）显式区分。**只改 01 目录；静态交付，不上 Godot 实机。**

## 1. 适用账号

01 执行账号（引擎/全馆功能）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\02\repo\docs\B4引擎实装需求卡_v1.md` —— 282-A 产物（字段定义/语义/挂载位置母本）。
2. `D:\work\01\repo\01\godot\scripts\exhibit_host.gd` —— 实装对象（max_running 现状 L40：@export_range(1,4) 默认 1）。
3. `D:\work\01\repo\01\docs\F4设备实例预算表_v1.md` —— B-04 占位行。
4. `D:\work\02\repo\docs\B4_co_active_max实测口径卡_v1.md` —— 272-B 产物（实测口径，本任务不做实测）。
5. `D:\work\01\repo\01\scripts\gd_symbol_check.py` + `gd_naming_check.py` —— 符号自检。
6. `D:\work\01\repo\01\scripts\verify_all.py` + `release_check.py` —— 回归口径。

## 3. 交付物（路径列表）

- [ ] **co_active_max 引擎实装**：exhibit_host.gd 新增 `@export_range(1, 6) var co_active_max: int = 3`（snake_case，同屏激活上限，注释写明与 max_running 的语义区分）；激活管理路径接入该字段的静态判读点（当前激活计数 > co_active_max 时抑制新激活的口径）。
- [ ] **静态验收**：gd 符号 MISS 0 / FAIL 0；实测标「待实测」（真跑实测按 272-B 口径，本任务不做）。
- [ ] `D:\work\01\repo\01\docs\TASK-296-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不上 Godot 实机；不下载/不启动模拟器；不销账 B-4（待实测+回写规范）；不改 02/03/04/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. hard 门禁回归（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. gd 符号自检：`py -3.7 .\01\scripts\gd_symbol_check.py` + `gd_naming_check.py` → MISS 0、FAIL 0，贴输出。
3. 实装自证：贴 co_active_max 字段与判读点关键行 diff + 「待实测」声明。
4. 封版硬断言回归（预期 `硬断言 FAIL 0 处`、rc=0）。

## 5. 红线

- **不上 Godot 实机**；**不下载 / 不启动**任何二进制、模拟器进程。
- **不臆造「已实测」**；只改 01 目录；不改 02/03/04/05 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 240 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-296-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若引擎结构与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
