# godot first_boot 手册 v9（docs/godot_first_boot_v9.md · TASK-376-O）

> TASK-376-O 交付。v8 的滚动：吸收 hp2100 内置注册、altair canonical 二阶归一、nova 注入/灯条补齐。

## ① v9 变更段（v8 → v9）

1. **新增 simh-hp2100 内置注册**：网关 `EMULATORS` 现有 7 条（fake / mame-apple2 / simh-altair-8800 / simh-hp2100 / simh-nova / simh-pdp8 / stella）。首验时 hp-2100 不再依赖 `apply_slots`，裸网关也能正确识别；二进制未装仍报 `EMULATOR_BINARY_MISSING` 并指向 `third_party/simh/hp2100` / `SIMH_HP2100_BIN`。
2. **altair key 归一升级为两阶**：`slot_loader.canonical()` 先查显式别名，再按去分隔符做注册表匹配，`simh-altair8800`（03 线 runtime 写法）/ `simh-altair-8800` / `simh_altair_8800` 三种写法等价落到 canonical id；不再靠穷举别名。
3. **simh-nova 注入与灯条**：nova 后端补 `stdin=PIPE` 真注入（失败回落命令文件）+ 16 位 mono1 灯条帧（`sink=indicator_lamps`，10 fps）。首验时 nova 若已装二进制，灯条应有数据流；未装则仍停 `binary_missing`。
4. **动态数据**：完工包 ready 98；门禁 107/107；doctor 14 项 / 3 阻断（全为待装二进制）。

## ② 首验四行自检（不变）

`startup_check.gd`：目录可读 / meta 可读 / 槽位表可读 / 内容包计数；HUD 逐项 PASS/FAIL，可降级不崩溃。

## ③ 首验注意（v9 口径）

- 三台真跑（mame-apple2 / simh-pdp8 / stella）二进制已就位，后端管线待实现；altair / nova / hp2100 待用户装二进制（见 376-I）。
- mame `-version` 探测可能 15s 超时或触发 WMIC 拦截（环境侧，见 376-K/376-R），**不影响**设备启动与灯条。
- 内容包计数以 `pkg_registry.discover_packages_full()` 为准（ready 98 / wip 0）。

## ④ 回滚与对照

- 若首验异常，回滚点：`gateway.py` 的 `EMULATORS` 增补可整段摘除（旧行为=仅槽位注册）；`slot_loader.canonical` 退回单查 ALIASES 即恢复 371 行为。两处均在 PR 内单文件可逆。
