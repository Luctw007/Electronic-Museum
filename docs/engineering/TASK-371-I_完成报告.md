# TASK-371-I 完成报告

## 任务
滚动三台真跑 + altair/nova 待装二进制口径，登记待用户装二进制。

## 执行
跑 launch_device 五台 --dry-run（apple-ii/pdp8/atari-2600/altair-8800/data-general-nova），读取决策链。

## 结论
三台二进制就位（mame.exe/pdp8.exe/stella.exe → 真实后端）；altair-8800、data-general-nova 二进制未就位 → EMULATOR_BINARY_MISSING（待装口径已登记）；不代装。

## 交付物
- docs/真跑待装登记_371I.md（新增，合并三台+altair+nova）。

## 遗留/未做
- 三台后端管线待实现；altair/nova 待用户装 SIMH 二进制；69 项实机走查待用户。
