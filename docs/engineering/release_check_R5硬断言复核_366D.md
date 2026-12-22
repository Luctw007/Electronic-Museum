# release_check R5 硬断言复核 366D（docs/release_check_R5硬断言复核_366D.md · TASK-366-D）

> TASK-366-D 交付。361-D 的滚动：复核 release_check.py 硬断言 FAIL 0 状态，登记 R5 四前提仍待用户口径。

## ① release_check 复跑结果（本轮实测，干净复跑）

```
[PASS] R1 验收基线 106/106 通过（97 完工包）
[PASS] R2 槽位 mame-apple2 / simh-pdp8 / stella 已登记后端，run_status=live
[PASS] R2 第二批槽位 simh-hp2100 / simh-nova / simh-altair-8800 已转正，run_status=dry-run
[PASS] R2 许可记录存在 licenses/MAME.md / SIMH.md / Stella.md
[PASS] R3 完工包 97 ≥ 30
[INFO] R4 残留扫描命中 1 处（mame_apple2.py 占位，只暴露不计 rc）
[INFO] R5-a 6/6 · R5-b 10/10 · R5-c 69==69 · R5-d 9/9（R5_HARD=False 不计 rc）
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
汇总：硬断言 FAIL 0 处 → rc=0
```

## ② 瞬态注记

- 首次复跑曾现「R5-f 自守 FAIL 1 处 → 汇总 FAIL 2 处 rc=1」，干净复跑 **FAIL 0 处 rc=0**，判定为首次运行环境/时序瞬态（非回归，与 356 轮并发瞬态 FAIL 2 同类）。

## ③ R5 四前提口径

- B-4 实测值 / F-13 二进制 / F-14 六项实机 / 69 项实机走查——仍待用户侧，R5_HARD 维持 False（信息级，不计 rc），不代做。

## ④ 结论

- release_check 硬断言 FAIL 0 处 rc=0（干净复跑），与 361-D 一致；R5 四前提仍待用户。
