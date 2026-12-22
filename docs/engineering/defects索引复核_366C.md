# defects 索引复核 366C（docs/defects索引复核_366C.md · TASK-366-C）

> TASK-366-C 交付。361-C 的滚动：核对 closed/open 状态与各 DEFECT-RUN-xx 档案一致，登记 366 轮新缺陷（若有）。

## ① 缺陷状态表（gen_defects_index --dry-run 实测）

| 档案 | 状态 | 说明 |
|---|---|---|
| DEFECT-RUN-01 ~ RUN-06 | closed | （母本沿用） |
| DEFECT-RUN-07 | open | 实机首验缺陷 · 修复待用户确认 |
| DEFECT-RUN-08 | open | -（提交 - · 任务 -） |

计 8 条：closed 6 / open 2（缺状态按 open 计），与 361-C 一致。

## ② 一致性核对

- `gen_defects_index.py --dry-run` 解析与 docs/defects/index.md 一致，rc=0。
- 366 轮 m0/m1b 复验发现的两处 fake_emulator 竞态（366-B）已修复，未新增缺陷档案（属回归修复，不入缺陷索引，登记在 m0_m1b稳定性复验_366B.md）。

## ③ 结论

- 缺陷索引 8 条 closed 6/open 2 无漂移；RUN-07/RUN-08 仍 open，均不代闭环。
