# defects 索引复核 381C（docs/defects索引复核_381C.md · TASK-381-C）

> TASK-381-C 交付。376-D 的滚动：核对 closed/open 状态与各 DEFECT-RUN-xx 档案是否一致，登记 381 轮新缺陷（若有）。

## ① 缺陷状态表（`gen_defects_index.py --dry-run` 实测）

| 档案 | 状态 | 修复提交 | 关联任务 | 与 index.md 一致 |
|---|---|---|---|---|
| DEFECT-RUN-01 | closed | - | - | 一致 |
| DEFECT-RUN-02 | closed | ba72577 | - | 一致 |
| DEFECT-RUN-03 | closed | dd67bfb | - | 一致 |
| DEFECT-RUN-04 | closed | 92b1b0d | - | 一致 |
| DEFECT-RUN-05 | closed | 02dd2d7 | - | 一致 |
| DEFECT-RUN-06 | closed | 02dd2d7 | - | 一致 |
| DEFECT-RUN-07 | open | d85e0f9 | - | 一致 |
| DEFECT-RUN-08 | open | - | - | 一致 |

```
$ python scripts/gen_defects_index.py --dry-run
DEFECT-RUN-07    [open] 实机首验缺陷 · 修复待用户确认（提交 d85e0f9 · 任务 -）
DEFECT-RUN-08    [open] -（提交 - · 任务 -）
--dry-run：不写文件
计 8 条：closed 6 / open 2（缺状态按 open 计）
rc=0
```

## ② 一致性核对

- 8 个 `DEFECT-RUN-*.md` 档案全部被扫描到，无漏登记、无孤儿档案；`docs/defects/index.md`（833 字节，自动生成头，勿手工编辑）逐行与 dry-run 输出一致。
- 状态分布 closed 6 / open 2，与 376-D、371-D 完全相同，零漂移。
- 381 轮 A~T 二十卡中，仅 S 卡动了代码（`scripts/emulator_doctor.py` 探测阈值 15s→45s），属"探测参数"而非功能缺陷修复，且未产生新 FAIL 记录，故不新增缺陷档案。

## ③ 结论

- 缺陷索引 8 条维持 closed 6 / open 2；RUN-07（修复待用户确认）与 RUN-08（06 线现场交接）继续 open，**01 线不代闭环**。
- 本轮无新缺陷登记，索引与档案一致，`index.md` 无需重生成（本轮未写该文件，仅 dry-run）。

## ④ 带出项

- RUN-08 标题与关联任务仍为空，属 06 线交接档案不全，建议 06 线补标题后由 01 线重跑 `gen_defects_index.py` 刷新 index（本轮不代填）。
