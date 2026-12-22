# 真跑 launch 前置检查表 v5（docs/真跑launch前置检查表_v5.md · TASK-356-H）

> TASK-356-H 交付。351-I v4 的滚动（v5）：复核三台真跑 launch 链前置条件，登记待用户装二进制口径。

## ① 三台 × 用户侧前置检查表

| 槽位 | 二进制就位 | ROM/介质就位 | 网络配置无关 | 判定 |
|---|---|---|---|---|
| mame-apple2 | 就位（third_party\mame\mame.exe 或 MAME_BIN；ver 探测超时） | 待用户自备（roms\apple2\） | 全本地、无联网 | 二进制就位 → 真实后端 |
| simh-pdp8 | 就位（third_party\simh\pdp8.exe 或 SIMH_PDP8_BIN；ver 有 SIMH 横幅） | 待用户自备（roms\simh\） | 同上 | 二进制就位 → 真实后端 |
| stella | 就位（third_party\stella\stella.exe 或 STELLA_BIN；ver 无输出） | 待用户自备（roms\a2600\） | 同上 | 二进制就位 → 真实后端 |

## ② 决策链口径

- 二进制就位 → 真实后端；未就位 → 直起拒绝 / EMULATOR_BINARY_MISSING + doctor 指引（与 launch_lib.decision_chain 同源，三台 dry-run rc=0）。

## ③ 本轮新注记（simh-altair-8800 注册后）

- 356-B 补注册后，altair-8800 决策链：`二进制未就位 → EMULATOR_BINARY_MISSING + doctor 指引（把二进制放入 third_party\simh\altair8800 或设 SIMH_ALTAIR_BIN）` rc=0——链路已解锁，待用户装二进制。

## ④ 声明

- 01 线不下载、不代编译、不代放置二进制与 ROM（红线 FR-E3）。
