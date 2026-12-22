# defects 索引复核 371D（docs/defects索引复核_371D.md · TASK-371-D）

> TASK-371-D 交付。366-C 的滚动：核对 closed/open 状态与各 DEFECT-RUN-xx 档案一致，登记 371 轮新缺陷（若有）。

## ① 缺陷状态表（gen_defects_index --dry-run 实测）

| 档案 | 状态 | 说明 |
|---|---|---|
| DEFECT-RUN-01 ~ RUN-06 | closed | （母本沿用） |
| DEFECT-RUN-07 | open | 实机首验缺陷 · 修复待用户确认 |
| DEFECT-RUN-08 | open | -（提交 - · 任务 -） |

计 8 条：closed 6 / open 2（缺状态按 open 计），与 366-C 一致。

## ② 一致性核对

- `gen_defects_index.py --dry-run` 解析与 docs/defects/index.md 一致，rc=0。
- 371 轮 371-B 注册 simh-nova + altair key 归一、371-C 复验，均未新增缺陷档案（属注册/复验类，不入缺陷索引）。

## ③ 结论

- 缺陷索引 8 条 closed 6/open 2 无漂移；RUN-07/RUN-08 仍 open，均不代闭环。
