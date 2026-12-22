# defects 索引复核 386C（docs/defects索引复核_386C.md · TASK-386-C）

> TASK-386-C 交付。381-C 的滚动：核对 closed/open 状态与各 `DEFECT-RUN-xx` 档案是否一致，登记 386 轮新缺陷（若有）。只读扫描 + dry-run，不写 index.md。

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
| DEFECT-RUN-08 | open（标题"-"） | - | - | 一致（字段缺口见 386-S） |

```
$ python scripts/gen_defects_index.py --dry-run
DEFECT-RUN-08    [open] -（提交 - · 任务 -）
--dry-run：不写文件
计 8 条：closed 6 / open 2（缺状态按 open 计）
rc=0
```

## ② 一致性核对

- 8 个 `DEFECT-RUN-*.md` 全部被扫到（目录内仅这 8 份 + index.md），无漏登记、无孤儿档案。
- `docs/defects/index.md` 833 字节，自动生成头完整，表格 8 行与 dry-run 逐行一致（编号/状态/提交/任务四列均对齐）。
- 状态分布 closed 6 / open 2，与 381-C、376-D、371-D 完全相同，零漂移。
- RUN-07 仍 open：`> 状态：…修复待用户确认` 命中 PENDING_MARKS（"待用户确认"），生成器优先判 open，属设计行为，不是漏闭合。
- RUN-08 仍 open：06 线现场交接档在跑第七轮修复，用户尚未确认置 closed。

## ③ 386 轮新增缺陷判定

- 386 轮 A~T 二十卡全部为**文档级复核/登记**，无一行功能代码改动（唯一代码侧动作是自检脚本调用，未改源码）。
- 自证脚本均 rc=0：release_check 硬断言 FAIL 0、gd_symbol MISS 0、msg_inventory 未登记 0、doctor 阻断 3 项均为"用户未装二进制"（环境项，非代码缺陷）。
- 故**本轮新增缺陷 0 条**，`docs/defects/` 不新增档案，`index.md` 不重生成（本轮未写该文件，仅 dry-run）。

## ④ 带出项（交归属线）

- RUN-08 标题为"-"、关联任务为"-"，根因是档案元数据体例与生成器正则不匹配（H1 缺全角括号、状态行非 `> 状态：` 引用块、正文无 TASK 编号），已由 386-S 出待补清单与改法口径，交 06 线；01 线不代填。

## ⑤ 结论

缺陷索引 8 条维持 closed 6 / open 2，索引与档案零漂移，386 轮无新缺陷；RUN-07 / RUN-08 的 open 状态均有明确归属方，01 线不代闭环。
