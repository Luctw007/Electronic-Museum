# TASK-381-C_完成报告（缺陷索引复核卡）

> 01 工程线 TASK-381-C 交付。完成日期：2026-12-10。正文字数（不含验收日志）：526。

## 一、任务与口径

滚动 defects 索引，核对 `docs/defects/index.md` 的 closed/open 状态与 8 个 `DEFECT-RUN-*.md` 档案是否一致，并登记 381 轮新缺陷（若有）。交付 `docs/defects索引复核_381C.md`，门槛 ≥800 字节。口径：只 dry-run、不写索引文件，`index.md` 头注明"自动生成，勿手工编辑"；open 项不代闭环。

## 二、执行动作

1. 读 `docs/defects/index.md`（833 字节）与母本 `docs/defects索引复核_376D.md`（1275 字节）；核对任务卡引用的 `_376C.md` 不存在，实际为 `_376D.md`，按实际取母本。
2. 跑 `python scripts/gen_defects_index.py --dry-run`，取 8 行状态与末行计数。
3. 比对 index.md 表格与 dry-run 输出，逐行核修复提交与状态。
4. 判断本轮是否新增缺陷：381 轮唯一代码改动是 S 卡的 `emulator_doctor.py` 探测阈值，属参数调整、无新 FAIL，故不立档案。
5. 交叉核对档案标题、修复提交与索引表三列是否错列或串行，确认 8 条一一对应。

## 三、结论与实测

复核文档 2072 字节，超门槛 800。计数 **计 8 条：closed 6 / open 2**，与 376-D、371-D 完全一致，零漂移；rc=0，无孤儿档案、无漏登记。按"缺状态按 open 计"的口径，RUN-08 元数据不全也不会被误判为 closed，这是索引可信的关键。RUN-07（修复待用户确认，提交 d85e0f9）与 RUN-08（06 线现场交接，标题与任务均空）维持 open，01 线不代闭环。本轮未写 `index.md`，仅 dry-run。

## 四、遗留/未做

① RUN-08 元数据不全（标题、关联任务为空），属 06 线，建议补后重跑生成器；② 未重生成 index.md（本轮无状态变更，无必要）；③ 未做跨线缺陷合并（02/03 线缺陷归各自线）；④ RUN-07 是否可关待用户确认。

## 五、工程备注

生成器为本线只读依赖；索引文件由状态变更方触发重生成，本线只在复核时读、不越权写，避免两条线互相覆盖。本轮无 git 操作。文档写作遵循 376-D 的"状态表 + 一致性核对 + 结论 + 带出项"四段式，便于检索引擎与后续轮次衔接。

---

## 验收日志

```text
$ stat -c%s docs/defects索引复核_381C.md
2072                       # 门槛 ≥800 → 通过

$ python scripts/gen_defects_index.py --dry-run
DEFECT-RUN-01    [closed] 实机首验缺陷 · closed（提交 - · 任务 -）
DEFECT-RUN-02    [closed] 实机首验缺陷 · closed（提交 ba72577 · 任务 -）
DEFECT-RUN-03    [closed] 实机首验缺陷 · closed（提交 dd67bfb · 任务 -）
DEFECT-RUN-04    [closed] 实机首验缺陷 · closed（提交 92b1b0d · 任务 -）
DEFECT-RUN-05    [closed] 实机首验缺陷 · closed（提交 02dd2d7 · 任务 -）
DEFECT-RUN-06    [closed] 实机首验缺陷 · closed（提交 02dd2d7 · 任务 -）
DEFECT-RUN-07    [open] 实机首验缺陷 · 修复待用户确认（提交 d85e0f9 · 任务 -）
DEFECT-RUN-08    [open] -（提交 - · 任务 -）
--dry-run：不写文件
计 8 条：closed 6 / open 2（缺状态按 open 计）
rc=0

$ ls docs/defects/
DEFECT-RUN-01.md ... DEFECT-RUN-08.md  index.md      # 8 档案 + 索引，无孤儿
```
