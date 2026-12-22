# godot first_boot 手册 v6（docs/godot_first_boot_v6.md · TASK-361-N）

> TASK-361-N 交付。v5 的滚动：吸收 simh-altair8800 注册与 m0/m1b 排查结论。

## ① v6 变更段

- 新增 simh-altair8800 注册说明：网关 EMULATORS 已注册 `simh-altair-8800`（module `gw.emulators.simh_altair_8800`、binary_env `SIMH_ALTAIR_BIN`、binary_hint `third_party/simh/altair8800`），首验需装二进制，否则 `EMULATOR_BINARY_MISSING` + doctor 指引。
- 新增 m0/m1b 瞬态 FAIL 排查结论：固定端口冲突（并发/端口占用），非缺陷；首验门禁须串行执行，镜像复跑待正常模式完成后再启。

## ② 首验四行自检（不变）

startup_check.gd 四行：目录可读 / meta 可读 / 槽位表可读 / 内容包计数；HUD 逐项 PASS/FAIL，可降级不崩溃。

## ③ 首验注意

- 三台真跑（mame-apple2/simh-pdp8/stella）二进制已就位，后端管线待实现；simh-altair-8800 待装二进制（见 361-S）。
- emulator_doctor 可能因 WMIC 黑名单拦截 SIGTERM（环境侧，见 361-Q），不影响首验。
