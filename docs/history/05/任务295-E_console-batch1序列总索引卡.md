# 任务 295-E（05 线）：console-batch1 序列总索引卡（00-34 号）

> 编号：TASK-295-E · 所属：05 游戏机线 · 本轮 05 线共 13 个子任务（积分合计 1300 workbuddy）。
> 背景：console-batch1 序列已至 34 号（00 调研总览 ~ 33 收官核对卡）。本任务做序列总索引卡。只改 05 目录，纯文档索引。

## 1. 适用账号
05 执行账号。只改 `D:\work\05\`。

## 2. 前置（逐一读）
1. `D:\work\05\repo\docs\research\console-batch1\` 目录清单（只读扫描）。
2. `D:\work\05\repo\docs\research\console-batch1\00_调研总览.md` —— 序列总纲。
3. `D:\work\05\repo\docs\research\console-batch2\` 目录清单（只读，交叉引用）。

## 3. 交付物
- [ ] `D:\work\05\repo\docs\research\console-batch1\35_console-batch1序列总索引_v1.md`（≥2500 字节）：①00-34 号逐号索引表（编号/名称/性质（调研/预研/准备/收官）/关联设备/状态）；②与 console-batch2 交叉引用表；③检索指引。
- [ ] `D:\work\05\repo\docs\TASK-295-E_完成报告.md`。

> 边界：纯索引；不产包、不改 jsonl；不改 01/02/03/04 线。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：
1. `py -3.7 .\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0。
2. 索引自证：贴字节数（>2500）+ 逐号索引表命中（≥34 行）。

## 5. 红线
纯索引；不下载 ROM/BIOS/二进制/贴图；不臆造；只改 05 目录；完成报告 500–600 字（不含日志块）；不含 git 条款。

## 6. 积分预算上限
≤ 100 积分（本轮 05 线共 13 个子任务，合计 1300 workbuddy）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-295-E_完成报告.md`

## 8. 自包含说明
接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
