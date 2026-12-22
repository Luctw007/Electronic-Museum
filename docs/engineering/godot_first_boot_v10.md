# godot first_boot 手册 v10（docs/godot_first_boot_v10.md · TASK-381-N）

> TASK-381-N 交付。v9 的滚动：吸收 nova 灯条核实结论、hp2100 注册现状、mame 探测阈值调整与 381 轮门禁口径。

## ① v10 变更段（v9 → v10）

1. **nova 灯条：代码侧可验、真机待二进制**。`--selftest` 三断言 PASS（mono1 16 位编码 2 字节 / stdin 注入回读 PROBE / 无进程回落 False）；但 `slot:simh-nova` 仍 MISSING，真机对灯未做。首验时若用户已把 nova 二进制放进 `third_party\simh\nova` 或设 `SIMH_NOVA_BIN`，灯条应在 `indicator_lamps` sink 上以 10 fps 出帧；未装则停 `binary_missing`，属预期。
2. **hp2100 内置注册**（v9 已入，本版复述口径）：网关 `EMULATORS` 7 条（fake / mame-apple2 / simh-altair-8800 / simh-hp2100 / simh-nova / simh-pdp8 / stella），裸网关可识别 hp-2100，二进制未装报 `EMULATOR_BINARY_MISSING` 并指向 `third_party/simh/hp2100` + `SIMH_HP2100_BIN`。
3. **mame 版本探测恢复可读**：doctor 对 mame 的 `-version` 探测阈值由 15s 调至 45s（`DCM_MAME_PROBE_TIMEOUT` 可覆盖），首验时能看到 `0.289 (mame0289)`；此前"探测失败"是阈值过小导致的假阴性，不是二进制损坏。体检全程约 93s，属正常。
4. **动态数据（勿硬编码）**：完工包 ready 99（并行期探测到 100）／门禁 108/108（2026-12-10 统筹实测，rc=0，2m22s）／doctor 14 项 / 3 阻断（全为待装二进制）。包数随内容线并行变动，界面侧一律实时取 `pkg_registry.discover_packages_full()`。

## ② 首验四行自检（不变）

`startup_check.gd`：目录可读 / meta 可读 / 槽位表可读 / 内容包计数；HUD 逐项 PASS/FAIL，可降级不崩溃。gd 符号自检 17 文件 / funcs 186 / signals 8 / MISS 0。

## ③ 首验注意（v10 口径）

- 三台真跑（mame-apple2 / simh-pdp8 / stella）二进制就位，后端管线待实现；altair / nova / hp2100 三处待用户装二进制（见 381-H）。
- mame 探测会触发环境侧 WMIC 黑名单提示，**不影响**设备启动、不影响灯条、不影响首验四行自检。
- 灯条 SR 位序与面板键位语义标 **[需核实]**，首次真机对灯时逐个按键位核对，勿以文档位序当结论。
- 第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）仍预留，首验界面不应出现其入口。

## ④ 回滚与对照

- 若首验异常：`emulator_doctor.py` 的阈值改动可整段回退（删 `MAME_PROBE_TIMEOUT` 与 `probe_timeout_for`，`probe_version` 恢复固定 15s）即回 v9 行为；`gateway.py` 的 `EMULATORS` 增补可整段摘除；`slot_loader.canonical` 退回单查 ALIASES 即恢复 371 行为。三处均为单文件可逆。
- 与 04 线衔接：灯条订阅、HUD 渲染属 04 线，本文只给后端契约（sink / format / fps）。
