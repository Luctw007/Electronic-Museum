# TASK-366-N 完成报告

## 任务
滚动 godot first_boot 手册到 v7，吸收 m0/m1b 复验结论。

## 执行
基于 v6 母本，追加 366-B 复验结论（竞态已修复 + 门禁串行纪律）。

## 结论
v7 新增：m0 回滚/save 竞态已修复、门禁 m0/m1b 须串行避免连续 spawn；四行自检口径不变。

## 交付物
- docs/godot_first_boot_v7.md（新增）。

## 遗留/未做
- 首验手册不代装二进制；emulator_doctor WMIC 拦截并入 366-Q 注记。
