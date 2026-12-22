# release_check R5 硬断言复核 391D（docs/release_check_R5硬断言复核_391D.md · 391-D · 工程线）

> 任务号：391-D｜线：01 工程线｜轮次：391 轮｜日期：2026-12-10
> 上游母本：`docs/release_check_R5硬断言复核_386D.md`（2731 字节）
> 许可：本文档随《箱庭电子博物馆》项目以 MIT 许可发布（Copyright © 2026 箱庭电子博物馆项目作者）

## ① 本轮实测（单次干净复跑，rc=0）

```
$ python //LUCTW/work/01/repo/01/scripts/release_check.py     # 输出 28 行
项目封版版本 0.1.0（网关版本 0.2.0 · 协议 v2，只读引用）
[PASS] R1 验收基线 110/110 通过（2026-12-10 18:50:19）
[INFO] R3 wip 清单（不计入 rc）：（无）
[PASS] R3 完工包 101 ≥ 30
[PASS] R2 槽位 mame-apple2 run_status=live（live/dry-run 合法；missing 判 FAIL）
[PASS] R2 槽位 simh-pdp8 run_status=live（live/dry-run 合法；missing 判 FAIL）
[PASS] R2 槽位 stella run_status=live（live/dry-run 合法；missing 判 FAIL）
[PASS] R2 第二批槽位 simh-hp2100 / simh-nova / simh-altair-8800 run_status=dry-run
[PASS] R2 许可记录存在 licenses/MAME.md / SIMH.md / Stella.md
[INFO] R4 gw\emulators\mame_apple2.py: 「占位」×1
[INFO] R5-a 台账 … 6/6 行 · R5-b 10/10 行 · R5-c 69 vs 69 一致 · R5-d 9/9 在案 · R5-e 命中 0
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康汇总：live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5 / missing 0（无）
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt
[INFO] R6 完工包 ready 101 / wip 0（恒信息级，不计 rc）
汇总：硬断言 FAIL 0 处 → rc=0
rc=0
```

- 全文件仅 28 行，`grep -c FAIL` = 5，其中 **4 处为断言说明文字**（"missing 判 FAIL"×3、R5-f 的"FAIL 0 处"）、1 处为汇总行"硬断言 FAIL 0 处"，**无一条以 `[FAIL]` 开头的实际失败行**。
- rc=0，单次复跑即通过，无瞬态。

## ② 与 386-D 对照

| 指标 | 386-D | 391-D | 变化 |
|---|---|---|---|
| 硬断言 FAIL | 0 | 0 | 持平 |
| rc | 0 | 0 | 持平 |
| R1 基线 | 109/109（03:01:33） | 110/110（18:50:19） | +1（内容包 ready 100→101） |
| R3 完工包 | 100 ≥ 30 | 101 ≥ 30 | +1（时点读数） |
| R6 live / dry-run / missing | 3 / 5 / 0 | 3 / 5 / 0 | 持平 |
| R5-a~e | 6/6 · 10/10 · 69==69 · 9/9 · 0 | 逐字相同 | 持平（信息级） |
| 输出行数 | 28 | 28 | 持平 |

- R1 引的是统筹缓存读数（`docs/verify_last.json`：total 110 / passed 110 / time 2026-12-10 18:50:19），本线按成本军规 #21 **未复跑 `verify_all`**。
- R5 台账文件名为 `全馆功能排期台账_v13.md` 与 `F系列待实机清单汇总_v8.md`，与 386-D 同源版本，未滚动。

## ③ R5 四前提口径（仍待用户，不转硬）

| 前提 | 本轮证据 | 结论 |
|---|---|---|
| B-4 实测值 | `device_budget_check` → `[SKIP] B-04 co_active_max`（PASS 9 / SKIP 2 / FAIL 0） | 待用户/02 线实测 |
| F-13 二进制 | doctor：altair8800 / hp2100 / nova 三处 MISSING | 待用户装二进制 |
| F-14 六项实机 | 无新增实测回填，执行卡仍挂账 | 待用户实机 |
| 69 项实机走查 | R5-c 成文一致 69==69，走查本身未执行 | 待用户实机 |

- `R5_HARD` 维持 **False**（信息级、不计 rc）；01 线不擅改该开关——改它等于把未完成项伪造成硬断言。
- 细账见 `docs/R5转硬四前提进度盘点卡_v15.md`（391-P）。

## ④ 本轮变化（386 → 391）

1. R1 基线 109→110、R3 完工包 100→101，均随内容包 ready 计数实时变化，属时点读数。
2. 新增"`grep -c FAIL` = 5 但无 `[FAIL]` 行"的判读，防止下轮把断言说明里的 FAIL 字样误读为失败。
3. 补记 R5 台账具体文件名与版本（v13 / v8），便于下轮核对台账是否滚动。
4. `[INFO]` 三类（R4「占位」注记、R6 计数、R3 wip 空）口径不变，均不计 rc。

## 遗留与下轮复测项

1. R4 `mame_apple2.py` 的「占位」注记（1 处）属骨架说明文字，历轮只暴露不整改；若要清需单开卡，不在本卡顺手改。
2. R5 四前提全部待用户；转硬前须补齐四项实测证据并由用户点头（391-P）。
3. 下轮复核沿用 `grep -c FAIL` 与 `[FAIL]` 行数双判读，避免误判。
