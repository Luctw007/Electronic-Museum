# defects 索引复核 361C（docs/defects索引复核_361C.md · TASK-361-C）

> TASK-361-C 交付。356-C 的滚动：核对 closed/open 状态与各 DEFECT-RUN-xx 档案一致，登记 361 轮新缺陷（若有）。

## ① 缺陷状态表（gen_defects_index --dry-run 实测）

| 档案 | 状态 | 说明 |
|---|---|---|
| DEFECT-RUN-01 | closed | （356 母本沿用） |
| DEFECT-RUN-02 | closed | |
| DEFECT-RUN-03 | closed | |
| DEFECT-RUN-04 | closed | |
| DEFECT-RUN-05 | closed | |
| DEFECT-RUN-06 | closed | |
| DEFECT-RUN-07 | open | 实机首验缺陷 · 修复待用户确认 |
| DEFECT-RUN-08 | open | -（提交 - · 任务 -） |

计 8 条：closed 6 / open 2（缺状态按 open 计），与 356-C 一致。

## ② 一致性核对

- `gen_defects_index.py --dry-run` 解析与 `docs/defects/index.md` 一致，rc=0。
- 361 轮无新缺陷登记（m0/m1b 瞬态 FAIL 已由 361-B 判为非缺陷，不入缺陷索引）。

## ③ 结论

- 缺陷索引 8 条 closed 6/open 2 无漂移；RUN-07/RUN-08 仍 open，均不代闭环（待用户重测 / 06 线接棒）。
