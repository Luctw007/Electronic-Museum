# TASK-371-O 完成报告

## 任务
滚动 godot first_boot 手册到 v8，吸收 simh-nova 注册与 m0/m1b 修复。

## 执行
基于 v7 母本，追加 simh-nova 注册、altair key 归一、m0/m1b 修复三项变更段。

## 结论
v8 新增：simh-nova 注册首验（装二进制否则 EMULATOR_BINARY_MISSING）、altair key canonical 归一、m0/m1b 修复说明；四行自检口径不变。

## 交付物
- docs/godot_first_boot_v8.md（新增）。

## 遗留/未做
- 首验手册不代装二进制；emulator_doctor WMIC 拦截并入 371-R 注记。
