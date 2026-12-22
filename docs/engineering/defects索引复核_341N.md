# defects 索引复核 341N（docs/defects索引复核_341N.md · TASK-341-N）

> TASK-341-N 交付。复核 gen_defects_index.py 对 RUN-01~08 的状态解析与 defects/index.md 现表一致，确认无漂移。

## ① dry-run 输出转录

```
DEFECT-RUN-01 [closed] 实机首验缺陷 · closed（提交 - · 任务 -）
DEFECT-RUN-02 [closed] 实机首验缺陷 · closed（提交 ba72577 · 任务 -）
DEFECT-RUN-03 [closed] 实机首验缺陷 · closed（提交 dd67bfb · 任务 -）
DEFECT-RUN-04 [closed] 实机首验缺陷 · closed（提交 92b1b0d · 任务 -）
DEFECT-RUN-05 [closed] 实机首验缺陷 · closed（提交 02dd2d7 · 任务 -）
DEFECT-RUN-06 [closed] 实机首验缺陷 · closed（提交 02dd2d7 · 任务 -）
DEFECT-RUN-07 [open] 实机首验缺陷 · 修复待用户确认（提交 d85e0f9 · 任务 -）
DEFECT-RUN-08 [open] -（提交 - · 任务 -）
--dry-run：不写文件
计 8 条：closed 6 / open 2（缺状态按 open 计）
RC=0
```

## ② RUN-01~08 状态登记表

| 编号 | 标题 | 状态 | 口径 |
|---|---|---|---|
| RUN-01~06 | 实机首验缺陷 · closed | closed | 修复已入 main |
| RUN-07 | 实机首验缺陷 · 修复待用户确认 | open | 修复完成待用户重测后置 closed |
| RUN-08 | - | open | 现场在 `D:\work\06\RUN-08_现场交接.md`（06 线 debug 专员接棒） |

## ③ 结论

- gen_defects_index.py --dry-run 解析（8 条：closed 6 / open 2）与 defects/index.md 现表**一致、无漂移**。
- RUN-07/RUN-08 均不代闭环：RUN-07 待用户重测、RUN-08 由 06 线闭环。
