# release_check R5 硬断言复核 381D（docs/release_check_R5硬断言复核_381D.md · TASK-381-D）

> TASK-381-D 交付。376-E 的滚动：复核 `release_check.py` 硬断言 FAIL 0 状态，登记 R5 四前提仍待用户口径。

## ① 本轮实测（单次干净复跑）

```
[PASS] R2 槽位 simh-hp2100 已转正，run_status=dry-run（live/dry-run 合法）
[PASS] R2 槽位 simh-nova 已转正，run_status=dry-run（live/dry-run 合法）
[PASS] R2 槽位 simh-altair-8800 已转正，run_status=dry-run（live/dry-run 合法）
[PASS] R2 许可记录存在 licenses/MAME.md / licenses/SIMH.md / licenses/Stella.md
[INFO] R4 gw\emulators\mame_apple2.py: 「占位」×1
[INFO] R4 残留扫描完成：命中 1 处（只暴露不计 rc）
[INFO] R5-a 台账 全馆功能排期台账_v13.md §① F-1~F-6 销账登记 6/6 行
[INFO] R5-b 台账 全馆功能排期台账_v13.md §② F-7~F-16 排期登记 10/10 行
[INFO] R5-c 汇总卡 F系列待实机清单汇总_v8.md 合计 69 vs 母本 9 行加和 69 一致
[INFO] R5-d 封版文档齐备性 9/9 文件在案
[INFO] R5-e 残留扫描 8 文件：命中 0 处
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康汇总：live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5 / missing 0
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt
[INFO] R6 完工包 ready 99 / wip 0
汇总：硬断言 FAIL 0 处 → rc=0
```

## ② 与 376-E 对照

| 指标 | 376-E | 381-D | 变化 |
|---|---|---|---|
| 硬断言 FAIL | 0 | 0 | 持平 |
| rc | 0 | 0 | 持平 |
| R6 live / dry-run / missing | 3 / 5 / 0 | 3 / 5 / 0 | 持平 |
| R5-a~R5-e | 6/6 · 10/10 · 69==69 · 9/9 · 0 | 同 | 持平（信息级） |
| 完工包 ready | 98 | 99 | +1（03 线 osborne-1） |

- 本轮为单次复跑即 FAIL 0，无瞬态；376-E 曾记录 371-E 的 m1b 环境瞬态，本轮未复现（m1b 亦单次 19 条断言全通过）。

## ③ R5 四前提口径（仍待用户，未转硬）

- B-4 实测值：`device_budget_check` 仍 `[SKIP] B-04 co_active_max`（PASS 9 / SKIP 2 / FAIL 0）。
- F-13 二进制：altair / nova / hp2100 三处仍 MISSING（doctor 3 项阻断）。
- F-14 六项实机、69 项实机走查：成文齐（R5-c 69==69、R5-d 9/9），走查本身未执行。
- `R5_HARD` 维持 False（信息级、不计 rc）；01 线不擅改该开关。

## ④ 结论

硬断言 FAIL 0 处、rc=0，R5 四前提全部仍待用户口径；本卡只登记，不代做、不转硬。四前提进度详见 381-P。
