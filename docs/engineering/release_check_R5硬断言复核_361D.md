# release_check R5 硬断言复核 361D（docs/release_check_R5硬断言复核_361D.md · TASK-361-D）

> TASK-361-D 交付。356-D 的滚动：复核 release_check.py 硬断言 FAIL 0，登记 R5 四前提仍待用户口径。

## ① release_check 复跑结果（本轮实测）

```
[PASS] R2 许可记录存在 licenses/MAME.md / licenses/SIMH.md / licenses/Stella.md
[INFO] R4 残留扫描完成：命中 1 处（mame_apple2.py「占位」×1，只暴露不计 rc）
[INFO] R5-a 台账 6/6 行状态+产物成文（R5_HARD=False 不计 rc）
[INFO] R5-b 排期登记 10/10 行成文（不计 rc）
[INFO] R5-c F系列待实机清单 合计 69 == 母本 9 行加和 69 一致（不计 rc）
[INFO] R5-d 封版文档齐备性 9/9 文件在案（不计 rc）
[INFO] R5-e 残留扫描 8 文件：命中 0 处（恒不计 rc）
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康：live 3 / dry-run 5 / missing 0
[INFO] R6 完工包 ready 95 / wip 1
汇总：硬断言 FAIL 0 处 → rc=0
```

## ② R5 四前提口径

- B-4 实测值 / F-13 二进制 / F-14 六项实机 / 69 项实机走查——仍待用户侧，R5_HARD 维持 False（信息级，不计 rc），不代做。

## ③ 结论

- release_check 硬断言 FAIL 0 处 rc=0，与 356-D 一致；R5 四前提仍待用户，状态无变化。
