# 真跑 launch 前置检查表 v2（docs/真跑launch前置检查表_v2.md · TASK-341-R）

> TASK-341-R 交付。复核三台真跑（MAME apple2 / SIMH pdp8 / Stella 2600）launch 链前置条件，
> 更新「用户侧前置检查表」v2。只改 01 目录，纯文档复核。同目录无 v1 母本，按本卡口径成文并注明。

## ① 三台 × 用户侧前置检查表

| 槽位 | 二进制就位 | ROM/介质就位 | 网络配置无关 | 判定 |
|---|---|---|---|---|
| mame-apple2 | 就位（`third_party\mame\mame.exe` 或 MAME_BIN；文件在，emulator_doctor ver 探测超时） | 待用户自备（`third_party\roms\apple2\`） | 本链全本地、无任何联网要求 | 二进制就位 → 真实后端（管线待后端实现） |
| simh-pdp8 | 就位（`third_party\simh\pdp8.exe` 或 SIMH_PDP8_BIN；文件在，ver 探测超时） | 待用户自备（`third_party\roms\simh\`） | 同上 | 二进制就位 → 真实后端（管线待后端实现） |
| stella | 就位（`third_party\stella\stella.exe` 或 STELLA_BIN；文件在，ver 无输出） | 待用户自备（`third_party\roms\a2600\`） | 同上 | 二进制就位 → 真实后端（管线待后端实现） |

## ② 决策链口径

- 二进制就位 → 真实后端；未就位 → 直起拒绝 / `EMULATOR_BINARY_MISSING` + doctor 指引。
- 检查表与 launch_lib.decision_chain 同源（三台 dry-run 输出「决策: 槽位 X 二进制就位 → 真实后端（管线待后端实现）」rc=0）。

## ③ 声明

- 01 线不下载、不代编译、不代放置二进制与 ROM（红线 FR-E3）；二进制与 ROM 由用户自备。
