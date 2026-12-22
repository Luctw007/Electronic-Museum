# TASK-371-D 完成报告

## 任务
滚动 defects 索引：核对 closed/open 状态与各 DEFECT-RUN-xx 档案一致，登记 371 轮新缺陷（若有）。

## 执行
跑 gen_defects_index.py --dry-run，解析 8 条档案状态，与 docs/defects/index.md 对照。

## 结论
8 条 closed 6/open 2，与 366-C 一致；RUN-07/RUN-08 仍 open；371 轮注册/复验动作不入缺陷索引。

## 交付物
- docs/defects索引复核_371D.md（新增，≥800 字节）。

## 遗留/未做
- RUN-07 修复待用户重测、RUN-08 现场在 06 线——均不代闭环。
