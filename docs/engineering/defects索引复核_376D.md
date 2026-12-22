# defects 索引复核 376D（docs/defects索引复核_376D.md · TASK-376-D）

> TASK-376-D 交付。371-D 的滚动：核对 closed/open 状态与各 DEFECT-RUN-xx 档案一致，登记 376 轮新缺陷（若有）。

## ① 缺陷状态表（gen_defects_index.py --dry-run 实测）

| 档案 | 状态 | 说明 |
|---|---|---|
| DEFECT-RUN-01 ~ RUN-06 | closed | 实机首验缺陷 · 已闭环（RUN-05/06 提交 02dd2d7） |
| DEFECT-RUN-07 | open | 实机首验缺陷 · 修复待用户确认（提交 d85e0f9） |
| DEFECT-RUN-08 | open | 提交 - · 任务 -（06 线现场交接） |

```
计 8 条：closed 6 / open 2（缺状态按 open 计）
--dry-run：不写文件
```

## ② 一致性核对

- `gen_defects_index.py --dry-run` 解析结果与 `docs/defects/index.md` 逐条一致，rc=0，无新增/漏登记档案。
- 376-B（hp2100 注册 + canonical 归一）、376-C（nova 注入/灯条补齐）均未新增缺陷档案：两者分别属「注册缺口补齐」与「骨架能力补齐」，改动后 m0_check 全通过、模块自测 PASS，未产生新 FAIL 记录。

## ③ 结论

- 缺陷索引 8 条 closed 6/open 2，与 371-D 无漂移。
- RUN-07（待用户确认修复）、RUN-08（06 线现场）维持 open，**01 线不代闭环**。
