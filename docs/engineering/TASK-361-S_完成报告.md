# TASK-361-S 完成报告

## 任务
登记 simh-altair8800 注册后的真跑待装二进制口径，不代装。

## 执行
读 356-B 注册结论 + 356-S 联动结论，跑 launch_device altair-8800 --dry-run 复核。

## 结论
simh-altair-8800 已注册（EMULATORS 5 条），决策链为"二进制未就位 → EMULATOR_BINARY_MISSING + doctor 指引"；待装口径登记为 binary_hint third_party/simh/altair8800 或 SIMH_ALTAIR_BIN；不代装二进制。

## 交付物
- docs/simh_altair8800待装登记_361S.md（新增）。

## 遗留/未做
- 待用户装 SIMH altair 二进制后转真实后端（不代装）。
