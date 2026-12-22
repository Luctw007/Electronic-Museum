# godot first_boot 手册 v7（docs/godot_first_boot_v7.md · TASK-366-N）

> TASK-366-N 交付。v6 的滚动：吸收 m0/m1b 复验结论。

## ① v7 变更段

- 吸收 366-B 复验结论：m0 回滚/save 两处竞态已修复（fake_emulator.py 产帧原子化 + save ack 用保存值），门禁 m0/m1b 稳定。
- 门禁执行纪律：m0/m1b 须串行执行、避免连续高频 spawn（连续 spawn 会触发「后端退出码 1」「0 条消息」环境瞬态，端口释放后自愈）。

## ② 首验四行自检（不变）

startup_check.gd 四行：目录可读 / meta 可读 / 槽位表可读 / 内容包计数；HUD 逐项 PASS/FAIL，可降级不崩溃。

## ③ 首验注意

- 三台真跑（mame-apple2/simh-pdp8/stella）二进制已就位，后端管线待实现；simh-altair-8800 待装二进制（见 366-S）。
- emulator_doctor 可能因 WMIC 黑名单拦截 SIGTERM（环境侧，见 366-Q），不影响首验。
