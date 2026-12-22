# TASK-376-E 完成报告

> 对应任务书：`01/任务376-E_release_check R5 硬断言复核卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/release_check_R5硬断言复核_376E.md`（新增，1641 字节）
- [x] 本报告

## 二、执行过程

1. 直接复跑 `python 01/scripts/release_check.py`，不预热、不并发，取干净单次结果。
2. 逐段核对输出：R1 验收基线引用 A 卡 107/107；R2 三份许可记录（MAME/SIMH/Stella）均 PASS，槽位分组 live 3 / dry-run 5；R3 完工包 98 ≥ 30 通过；R4 残留扫描命中 1 处（mame_apple2.py「占位」，只暴露不计 rc）；R5-a~e 五项信息级、R5-f 扩展自守 PASS；R6 槽位与第三批四台提示。
3. 判定 R5 四前提是否变化：四项均无新证据（B-4 无实测值、F-13 三处二进制仍缺、F-14 与 69 项走查需实机），故 R5_HARD 保持 False。
4. 与 371-E 逐项比对：硬断言 FAIL 0、rc=0、live 3 / dry-run 5、ready 98 四项完全一致，本次单跑即通过、无瞬态连锁。

## 三、验收结论

release_check 硬断言 FAIL 0 处、rc=0，与 371-E 一致。R5 四前提仍全部待用户侧，维持信息级（R5_HARD=False，不计 rc）；01 线不代做、不擅改开关——把未完成项设成硬断言等于伪造封版就绪，属红线。

单次取样即通过这一点本身可记：R5 的稳定性不依赖预热，后续轮次可继续单跑。

## 四、自证

尾部「汇总：硬断言 FAIL 0 处 → rc=0」；R5-f 明确「R1~R5 全硬断言 FAIL 0 处」；文档 1641 字节，原始输出按段收录可逐行对账。

## 五、遗留 / 未做

B-4 实测值 / F-13 二进制 / F-14 六项实机 / 69 项实机走查四项仍待用户；本轮仅复核未推进（进度盘点见 376-Q v12）。另：R1 引用的是 A 卡写入的 verify_last.json，故 A 卡必须先跑；该顺序依赖已写进登记卡总纲。

## 六、与任务书的漂移与红线

无漂移。任务书只要求「硬断言 FAIL 0 处 rc=0 + 贴字节数」，实际另收录 R1~R6 全段输出与同比表，属证据增强。红线：只改 01；未改 release_check.py；未接触许可与二进制文件。

## 验收日志

命令：`python 01/scripts/release_check.py`

```
[PASS] R2 许可记录存在 licenses/MAME.md / SIMH.md / Stella.md
[INFO] R4 gw\emulators\mame_apple2.py: 「占位」×1
[INFO] R5-a 6/6 · R5-b 10/10 · R5-c 69==69 · R5-d 9/9（R5_HARD=False）
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位 live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5 / missing 0
[INFO] R6 完工包 ready 98 / wip 0
汇总：硬断言 FAIL 0 处 → rc=0
RC=0
```
