# 任务 293-J（03 线）：hall-personal-batch2 证据索引复核卡

> 编号：TASK-293-J · 所属：03 内容线 · 本轮 03 线共 13 个子任务（积分合计 1300 workbuddy）。
> 背景：hall-personal-batch2 证据包索引（05 号）滚动登记至 S128+。本任务做复核（编号连续/引用一致）。只改 03 目录，纯复核+文档。

## 1. 适用账号
03 执行账号。只改 `D:\work\03\`。

## 2. 前置（逐一读）
1. `D:\work\03\repo\docs\research\hall-personal-batch2\05_证据包索引.md` —— 复核对象。
2. `D:\work\03\repo\docs\research\hall-personal-batch2\` 研究卡/口径卡证据引用（只读抽对）。
3. `D:\work\03\repo\docs\research\第三批研究卡收尾档案_v1.md` —— 证据编号总口径。

## 3. 交付物
- [ ] `D:\work\03\repo\docs\research\hall-personal-batch2\证据索引复核_v1.md`（≥2000 字节）：①索引条目复核表；②异常登记；③与 hall-mainframe 复核（293-I）的跨厅编号衔接确认。
- [ ] `D:\work\03\repo\docs\TASK-293-J_完成报告.md`。

> 边界：只复核不改索引；不产包；不改 01/02/04/05 线。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0。
2. 复核卡自证：贴字节数（>2000）+ 复核表命中。

## 5. 红线
只复核不改索引；零联网零下载；不臆造；只改 03 目录；完成报告 500–600 字（不含日志块）；不含 git 条款。

## 6. 积分预算上限
≤ 100 积分（本轮 03 线共 13 个子任务，合计 1300 workbuddy）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-293-J_完成报告.md`

## 8. 自包含说明
接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
