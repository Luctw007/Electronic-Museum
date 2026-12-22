# TASK-361-C 完成报告

## 任务
滚动 defects 索引：核对 closed/open 状态与各 DEFECT-RUN-xx 档案一致，登记 361 轮新缺陷（若有）。

## 执行
跑 `gen_defects_index.py --dry-run`，解析 8 条档案状态，与 docs/defects/index.md 对照。

## 结论
8 条 closed 6/open 2，与 356-C 一致；RUN-07（实机首验缺陷·修复待用户确认）、RUN-08 仍 open；361 轮无新缺陷（m0/m1b 瞬态 FAIL 判非缺陷不入索引）。

## 交付物
- docs/defects索引复核_361C.md（新增，≥800 字节）。

## 遗留/未做
- RUN-07 修复待用户重测、RUN-08 现场在 06 线——均不代闭环。
