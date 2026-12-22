# defects 索引复核 346F（docs/defects索引复核_346F.md · TASK-346-F）

> TASK-346-F 交付。341-N 的滚动复核（v2）：重复核 gen_defects_index.py 对 RUN-01~08 解析与 index.md 一致。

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

| 编号 | 状态 | 口径 |
|---|---|---|
| RUN-01~06 | closed | 修复已入 main |
| RUN-07 | open「修复待用户确认」 | 用户未重测 → 维持 open |
| RUN-08 | open | 现场指向 `D:\work\06\RUN-08_现场交接.md` |

## ③ RUN-07 / RUN-08 滚动注记段

- RUN-07：仍「待用户确认」（用户未重测则维持 open，不代闭环）；点选橙色高亮 + 左上 HUD「[选中] 组件名 + role」为待确认现象。
- RUN-08：现场仍指向 `D:\work\06\RUN-08_现场交接.md`，本轮无 06 线新进展 → 维持 open。

## ④ 结论

- dry-run 解析（8 条：closed 6 / open 2）与 index.md 现表**一致、无漂移**；两条 open 均不代闭环。
