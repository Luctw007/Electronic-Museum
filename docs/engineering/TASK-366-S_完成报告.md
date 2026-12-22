# TASK-366-S 完成报告

## 任务
滚动 simh-altair8800 待装二进制口径，不代装。

## 执行
读 361-S 母本，跑 launch_device altair-8800 --dry-run 复核。

## 结论
simh-altair-8800 已注册，决策链为"二进制未就位 → EMULATOR_BINARY_MISSING + doctor 指引"；待装口径 third_party/simh/altair8800 或 SIMH_ALTAIR_BIN；不代装。

## 交付物
- docs/simh_altair8800待装登记_366S.md（新增）。

## 遗留/未做
- 待用户装 SIMH altair 二进制后转真实后端（不代装）。
