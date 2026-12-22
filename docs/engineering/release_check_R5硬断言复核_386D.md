# release_check R5 硬断言复核 386D（docs/release_check_R5硬断言复核_386D.md · TASK-386-D）

> TASK-386-D 交付。381-D 的滚动：复核 `release_check.py` 硬断言 FAIL 0 状态，登记 R5 四前提仍待用户口径。

## ① 本轮实测（单次干净复跑，rc=0）

```
项目封版版本 0.1.0（网关版本 0.2.0 · 协议 v2，只读引用）
[PASS] R1 验收基线 109/109 通过（2026-12-10 03:01:33）
[INFO] R3 wip 清单（不计入 rc）：（无）
[PASS] R3 完工包 100 ≥ 30
[PASS] R2 槽位 mame-apple2 / simh-pdp8 / stella run_status=live
[PASS] R2 第二批槽位 simh-hp2100 / simh-nova / simh-altair-8800 run_status=dry-run
[PASS] R2 许可记录存在 licenses/MAME.md / SIMH.md / Stella.md
[INFO] R4 gw\emulators\mame_apple2.py: 「占位」×1（残留扫描命中 1 处，不计 rc）
[INFO] R5-a 6/6 行 · R5-b 10/10 行 · R5-c 69 vs 69 一致 · R5-d 9/9 在案 · R5-e 命中 0
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5 / missing 0
[INFO] R6 完工包 ready 100 / wip 0
汇总：硬断言 FAIL 0 处 → rc=0
```

## ② 与 381-D 对照

| 指标 | 381-D | 386-D | 变化 |
|---|---|---|---|
| 硬断言 FAIL | 0 | 0 | 持平 |
| rc | 0 | 0 | 持平 |
| R1 基线 | 108/108 | 109/109 | +1（03 线新完工包） |
| R6 live / dry-run / missing | 3 / 5 / 0 | 3 / 5 / 0 | 持平 |
| 完工包 ready | 99 | 100 | +1（时点读数） |
| R5-a~e | 6/6·10/10·69==69·9/9·0 | 同 | 持平（信息级） |

- R1 引用的是统筹缓存读数（`docs/verify_last.json`：total 109 / passed 109，2026-12-10 03:01:33），本线未复跑 `verify_all`。
- 单次复跑即 FAIL 0，无瞬态；`[INFO]` 三类（R4 占位注记、R6 计数、R3 wip 空）均为信息级，不计 rc，属既有口径。

## ③ R5 四前提口径（仍待用户，未转硬）

- B-4 实测值：`device_budget_check` 仍 `[SKIP] B-04 co_active_max`（PASS 9 / SKIP 2 / FAIL 0，本线实测 rc=0）。
- F-13 二进制：altair / nova / hp2100 三处仍 MISSING（doctor 3 项阻断）。
- F-14 六项实机：无新增实测回填，执行卡仍挂账。
- 69 项实机走查：R5-c 成文一致 69==69，走查本身未执行。
- `R5_HARD` 维持 False（信息级、不计 rc），01 线不擅改该开关。

## ④ 结论

硬断言 FAIL 0 处、rc=0，R1 基线 109/109 与统筹读数一致；R5 四前提全部仍待用户口径，本卡只登记、不代做、不转硬。四前提细账见 386-P。

## ⑤ 遗留

R4 那处「占位」注记（`mame_apple2.py`）属骨架说明文字，历史各轮均只暴露不整改，保持不动；若后续要清，需 01 线单独出卡，避免顺手改动。
