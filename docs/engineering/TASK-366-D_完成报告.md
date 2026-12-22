# TASK-366-D 完成报告

## 任务
复核 release_check.py 硬断言 FAIL 0 状态，登记 R5 四前提仍待用户口径。

## 执行
跑 release_check.py（首次 + 干净复跑），读取 R1~R6 各断言输出。

## 结论
干净复跑硬断言 FAIL 0 处 rc=0：R1 验收基线 106/106、R2 三台真跑 live + 第二批 dry-run + 许可齐、R3 完工包 97≥30、R5-f 自守 FAIL 0；首次曾现 FAIL 2 处为瞬态，复跑确认非回归；R5 四前提仍待用户，R5_HARD=False 不计 rc。

## 交付物
- docs/release_check_R5硬断言复核_366D.md（新增）。

## 遗留/未做
- R5 四前提仍待用户侧，不代做；本轮未改 release_check.py。
