# 任务 295-M（05 线）：console-batch2 研究卡勘误巡检（迷你任务）

> 编号：TASK-295-M · 所属：05 游戏机线 · 本轮 05 线共 13 个子任务（积分合计 1300 workbuddy）。
> 背景：console-batch2 研究卡（01-19 号）勘误巡检（迷你任务：只抽检 3 份）。只改 05 目录，纯巡检+文档。

## 1. 适用账号
05 执行账号。只改 `D:\work\05\`。

## 2. 前置（逐一读）
1. `D:\work\05\repo\docs\research\console-batch2\15_PlayStation研究卡.md` + `18_第二批主机研究卡.md` + `13_iPhone初代研究卡.md` —— 抽检 3 份。
2. `D:\work\05\repo\content\playstation\encyclopedia.md` —— 产包史实对照（只读）。

## 3. 交付物
- [ ] `D:\work\05\repo\docs\research\console-batch2\研究卡抽检巡检_v1.md`（≥1200 字节）：①3 份抽检表（史实/参数/需核实标注 vs 产包）；②勘误登记（列建议不改原文）；③抽检结论。
- [ ] `D:\work\05\repo\docs\TASK-295-M_完成报告.md`。

> 边界：只抽检 3 份（迷你）；不改研究卡原文；不产包；不改 01/02/03/04 线。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：
1. `py -3.7 .\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0。
2. 抽检卡自证：贴字节数（>1200）+ 3 份抽检表命中。

## 5. 红线
只巡检不改原文；不下载 ROM/BIOS/二进制/贴图；不臆造；只改 05 目录；完成报告 500–600 字（不含日志块）；不含 git 条款。

## 6. 积分预算上限
≤ 50 积分（迷你任务；本轮 05 线共 13 个子任务，合计 1300 workbuddy）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-295-M_完成报告.md`

## 8. 自包含说明
接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
