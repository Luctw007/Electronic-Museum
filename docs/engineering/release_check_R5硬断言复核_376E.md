# release_check R5 硬断言复核 376E（docs/release_check_R5硬断言复核_376E.md · TASK-376-E）

> TASK-376-E 交付。371-E 的滚动：复核 release_check.py 硬断言 FAIL 0 状态，登记 R5 四前提仍待用户口径。

## ① 本轮实测（干净复跑）

```
[PASS] R2 许可记录存在 licenses/MAME.md
[PASS] R2 许可记录存在 licenses/SIMH.md
[PASS] R2 许可记录存在 licenses/Stella.md
[INFO] R4 gw\emulators\mame_apple2.py: 「占位」×1
[INFO] R4 残留扫描完成：命中 1 处（只暴露不计 rc）
[INFO] R5-a 6/6 · R5-b 10/10 · R5-c 69==69 · R5-d 9/9（R5_HARD=False 不计 rc）
[INFO] R5-e 残留扫描 8 文件：命中 0 处
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康：live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5 / missing 0
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt
[INFO] R6 完工包 ready 98 / wip 0
汇总：硬断言 FAIL 0 处 → rc=0
```

## ② 与 371-E 对照

- 硬断言 FAIL 0 处、rc=0、R6 live 3 / dry-run 5、ready 98 —— 与 371-E 完全一致，无漂移。
- 本轮无瞬态：单次复跑即 FAIL 0（371-E 曾现 m1b 环境瞬态连锁后复跑恢复）；A 卡全量门禁 107/107 亦为单次通过。

## ③ R5 四前提口径

- B-4 实测值 / F-13 二进制 / F-14 六项实机 / 69 项实机走查——仍待用户侧；R5_HARD 维持 False（信息级，不计 rc），01 线不代做、不擅改 `release_check.py` 的 R5_HARD 开关。

## ④ 结论

- release_check 硬断言 FAIL 0 处 rc=0，R5 四前提仍待用户口径（详见 376-Q）。
