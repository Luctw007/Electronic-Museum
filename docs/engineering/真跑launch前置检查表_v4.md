# 真跑 launch 前置检查表 v4（docs/真跑launch前置检查表_v4.md · TASK-351-I）

> TASK-351-I 交付。346-H v3 的滚动（v4）：复核三台真跑 launch 链前置条件，更新「用户侧前置检查表」到 v4。

## ① 三台 × 用户侧前置检查表

| 槽位 | 二进制就位 | ROM/介质就位 | 网络配置无关 | 判定 |
|---|---|---|---|---|
| mame-apple2 | 就位（`third_party\mame\mame.exe` 或 MAME_BIN；doctor ver 探测超时） | 待用户自备（`third_party\roms\apple2\`） | 全本地、无联网 | 二进制就位 → 真实后端（管线待后端实现） |
| simh-pdp8 | 就位（`third_party\simh\pdp8.exe` 或 SIMH_PDP8_BIN；doctor ver 已出 SIMH 横幅） | 待用户自备（`third_party\roms\simh\`） | 同上 | 二进制就位 → 真实后端（管线待后端实现） |
| stella | 就位（`third_party\stella\stella.exe` 或 STELLA_BIN；ver 无输出） | 待用户自备（`third_party\roms\a2600\`） | 同上 | 二进制就位 → 真实后端（管线待后端实现） |

## ② 决策链口径

- 二进制就位 → 真实后端；未就位 → 直起拒绝 / EMULATOR_BINARY_MISSING + doctor 指引（与 launch_lib.decision_chain 同源，三台 dry-run rc=0）。

## ③ WMIC 拦截注记滚动

- 346-R 核查定位结果转入：脚本无字面 wmic/WMIC，拦截属环境侧黑名单（非脚本失败）；本轮仍拦截（见 351-R 处置落地），维持注记不闭环。

## ④ 声明

- 01 线不下载、不代编译、不代放置二进制与 ROM（红线 FR-E3）。
