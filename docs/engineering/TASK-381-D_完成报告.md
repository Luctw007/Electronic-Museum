# TASK-381-D_完成报告（release_check R5 硬断言复核卡）

> 01 工程线 TASK-381-D 交付。完成日期：2026-12-10。正文字数（不含验收日志）：511。

## 一、任务与口径

复核 `scripts/release_check.py` 的硬断言状态，要求 FAIL 0 处且 rc=0，并登记 R5 四前提（B-4 / F-13 / F-14 / 69 项）仍待用户口径。交付 `docs/release_check_R5硬断言复核_381D.md`。口径：只跑本脚本、不改 `R5_HARD` 开关；R5-a~R5-e 为信息级，不计 rc；完工包数按执行时刻实测登记。

## 二、执行动作

1. 按任务卡取母本，发现 `_376D.md` 实为缺陷复核文档，release_check 母本实际是 `docs/release_check_R5硬断言复核_376E.md`（1641 字节），按实际文件取用并在报告中回写偏差。
2. 单次干净复跑 `python scripts/release_check.py`，取尾部 16 行与汇总行。
3. 与 376-E 逐项对照：FAIL 数、rc、R6 三态分布、R5-a~e 计数、完工包数。
4. 交叉引用 device_budget_check 的 B-04 SKIP 与 doctor 的三项 MISSING，确认四前提未转绿。
5. 复核 R5-c 的 69 项一致性算法：汇总卡合计与母本 9 行加和是否用同一分母，确认 69==69 不是口径错配。

## 三、结论与实测

硬断言 **FAIL 0 处、rc=0**，R6 live 3 / dry-run 5 / missing 0，R5-a 6/6、R5-b 10/10、R5-c 69==69、R5-d 9/9、R5-e 命中 0，R5-f 自守 PASS。R5-c 用的是"汇总卡合计 vs 母本 9 行加和"两条独立路径，一致说明无漏项；R5-d 的 9/9 覆盖封版文档齐备性。与 376-E 相比唯一变化是完工包 ready 98→99（03 线 osborne-1），其余持平、无瞬态。R5_HARD 仍 False，四前提全部待用户。文档 2552 字节。

## 四、遗留/未做

① 四前提未动（B-4 缺实测、F-13 三处二进制缺、F-14 与 69 项需实机）；② 未改 `R5_HARD`；③ R4 的 `mame_apple2.py`「占位」×1 维持 INFO，属骨架注记未清（历史遗留）；④ 未做跨轮硬断言历史趋势图；⑤ 未保留各轮 release_check 原始输出，历史回溯只能靠文档摘录。

## 五、工程备注

本卡与 381-P 分工：D 只看 FAIL/rc 与计数，P 只盘四前提进度，避免两卡重复结论、也避免下轮重复排查同一项。脚本改动为零；无 git 操作。

---

## 验收日志

```text
$ stat -c%s docs/release_check_R5硬断言复核_381D.md
2552

$ python scripts/release_check.py | tail -8
[INFO] R5-e 残留扫描 8 文件：命中 0 处（无臆造残留）（恒不计 rc）
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康汇总：live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5（fake-slot,simh-altair-8800,simh-hp2100,simh-nova,fake）/ missing 0（无）
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt（预留方案态，321-A 维持暂停）
[INFO] R6 完工包 ready 99 / wip 0（恒信息级，不计 rc）
汇总：硬断言 FAIL 0 处 → rc=0
RC=0

$ python scripts/device_budget_check.py | tail -3
[SKIP] B-04 co_active_max 同屏激活上限（默认 3，02 线 B-4 待实测——占位）
汇总：PASS 9 行 / SKIP 2 项 / FAIL 0 处

# 阈值比对：硬断言 FAIL 0（阈值 =0）→ 通过；R6 missing 0（阈值 =0）→ 通过
```
