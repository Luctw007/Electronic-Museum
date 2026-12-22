# 三台真跑 launch 前置检查表 v7（docs/真跑launch前置检查表_v7.md · TASK-366-H）

> TASK-366-H 交付。v6 的滚动：三台真跑（MAME apple2 / SIMH pdp8 / Stella 2600）launch 前置检查表，登记待用户装二进制口径。

## ① 三台决策链（launch_device --dry-run 实测）

| 设备 | 槽位 | 决策 | 状态 |
|---|---|---|---|
| apple-ii | mame-apple2 | 二进制就位（third_party\mame\mame.exe）→ 真实后端 | 管线待后端实现 |
| pdp8 | simh-pdp8 | 二进制就位（third_party\simh\pdp8.exe）→ 真实后端 | 管线待后端实现 |
| atari-2600 | stella | 二进制就位（third_party\stella\stella.exe）→ 真实后端 | 管线待后端实现 |

## ② 前置检查项

- 三台二进制均已就位，但"真实后端"仅指二进制存在，后端管线（帧/音频/输入映射）待后端实现。
- 实测真跑仍待用户装二进制 + 69 项实机走查（用户侧，AI 不代做）。

## ③ 变化登记

- 与 v6 一致：三台二进制就位状态无变化；simh-altair-8800 仍待装二进制（见 366-S）。
