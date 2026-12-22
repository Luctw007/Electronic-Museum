# TASK-371-B 完成报告

## 任务
落地 368-T 新遗留：补注册 simh-nova 到 EMULATORS，并统一 altair key（引用名 vs 注册名），解锁 nova 真跑链路。

## 执行
1. 读 03 线 368轮总览.md 遗留原文 + gateway.py EMULATORS + simh_nova.py 模块对照。
2. 定位根因：① simh-nova 模块/manifest 已存在但未注册进 EMULATORS；② gateway cmd_start_device 直接 `emulator in EMULATORS` 判断，未走 slot_loader.canonical()，content 侧 `simh-altair8800` 查不到 `simh-altair-8800`。
3. 最小改动 gateway.py 两处：补注册 `simh-nova`（EMULATORS 5→6 条）+ cmd_start_device 加 canonical 归一。

## 结论
EMULATORS 探针 simh-nova/simh-altair-8800 均 True、总数 6；canonical(simh-altair8800)→simh-altair-8800、canonical(simh-nova)→simh-nova；nova 决策链由「未注册」解锁为「EMULATOR_BINARY_MISSING」。

## 交付物
- gw/gateway.py（改，补注册 + canonical 归一）
- docs/simh_nova注册_371B.md（新增）

## 遗留/未做
- simh-nova 二进制待用户装（third_party\simh\nova 或 SIMH_NOVA_BIN），不代装；altair key 彻底统一仍建议 03 线后续将 runtime 声明改为连字符命名（[需核实]）。
