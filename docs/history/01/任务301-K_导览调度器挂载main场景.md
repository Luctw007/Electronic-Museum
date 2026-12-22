# 任务 301-K（01 线）：导览调度器挂载 main.tscn（F-10 挂载点收口）

> 编号：TASK-301-K · 所属：01 工程线 · 本轮 01 线共 20 个子任务（301-A~301-T）。
> 背景：296-B 遗留——F-10 导览调度器 narr_tour_controller.gd 已实装但未挂 main.tscn（挂载点待实机轮）；291-E 报告亦记「新 gd 文件未挂 main.tscn」。本任务把 NarrTourController 节点接入 main.tscn，补齐场景挂载点。只改 01 目录，静态交付。

## 1. 适用账号
01 执行账号（引擎/全馆功能）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\01\repo\01\godot\scripts\narr_tour_controller.gd` —— 导览调度器（class_name NarrTourController，依赖 /root/Main/NarrPlayer）。
2. `D:\work\01\repo\01\godot\scenes\main.tscn` —— 挂载对象（ext_resource 区 + node 区现状，现无 NarrTourController 节点）。
3. `D:\work\01\repo\01\scripts\scene_check.py` —— S-01 load_steps / S-02 挂点校验。

## 3. 交付物（路径列表）
- [ ] main.tscn 增 NarrTourController 节点：ext_resource 声明（path=res://scripts/narr_tour_controller.gd）+ 顶层 node（parent="." 与 NarrPlayer/ExhibitHost 并列）；load_steps 同步 +1。
- [ ] 静态验收：`scene_check.py` S-01/S-02 全 PASS、rc=0；gd 符号 MISS 0 / 命名 FAIL 0；待实机项续挂（导览实机行为待用户实机）。
- [ ] `D:\work\01\repo\01\docs\TASK-301-K_完成报告.md`。

> 边界：不上 Godot 实机；不下载/不启动模拟器；不改 02/03/04/05 线；不销账 F-10。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\01\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\scene_check.py` → `总检 PASS`、rc=0，贴 S-01 load_steps 更新值 + S-02 挂点行。
3. 实装自证：贴 main.tscn 新增 ext_resource + node 关键行 diff + 待实机声明。

## 5. 红线
- 不下载/不启动 ROM/二进制、模拟器；不编造史实；挂载点以 narr_tour_controller.gd 依赖（NarrPlayer 路径）为准，不臆造。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\01\repo\01\docs\TASK-301-K_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、三条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
