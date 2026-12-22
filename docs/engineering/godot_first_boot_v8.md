# godot first_boot 手册 v8（docs/godot_first_boot_v8.md · TASK-371-O）

> TASK-371-O 交付。v7 的滚动：吸收 simh-nova 注册与 m0/m1b 修复。

## ① v8 变更段

- 新增 simh-nova 注册说明：网关 EMULATORS 已注册 `simh-nova`（module `gw.emulators.simh_nova`、binary_env `SIMH_NOVA_BIN`、binary_hint `third_party/simh/nova`），首验需装二进制，否则 `EMULATOR_BINARY_MISSING` + doctor 指引。
- altair key 归一说明：content 侧 `simh-altair8800` 经 slot_loader.canonical 归一为 `simh-altair-8800`（371-B 在 cmd_start_device 落 canonical）。
- m0/m1b 修复说明：366-B 已修复回滚/save 竞态，m0 复跑稳定；门禁须串行、避免高频 spawn。

## ② 首验四行自检（不变）

startup_check.gd 四行：目录可读 / meta 可读 / 槽位表可读 / 内容包计数；HUD 逐项 PASS/FAIL，可降级不崩溃。

## ③ 首验注意

- 三台真跑（mame-apple2/simh-pdp8/stella）二进制已就位，后端管线待实现；simh-altair-8800、simh-nova 待装二进制（见 371-I）。
- emulator_doctor 可能因 WMIC 黑名单拦截 SIGTERM（环境侧，见 371-R）。
