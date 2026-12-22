# TASK-361-N 完成报告

## 任务
滚动 godot first_boot 手册到 v6，吸收 simh-altair8800 注册与 m0/m1b 排查结论。

## 执行
基于 v5 母本，追加两项变更段（altair8800 注册首验口径、m0/m1b 瞬态 FAIL 串行门禁口径）。

## 结论
v6 新增：① simh-altair8800 注册首验（装二进制否则 EMULATOR_BINARY_MISSING）；② m0/m1b 固定端口冲突结论（门禁串行执行）。四行自检口径不变。

## 交付物
- docs/godot_first_boot_v6.md（新增）。

## 遗留/未做
- 首验手册不代装二进制；emulator_doctor WMIC 拦截并入 361-Q 注记。
