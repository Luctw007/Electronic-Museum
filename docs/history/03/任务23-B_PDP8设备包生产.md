# 任务 23-B（03 线 2/2）：PDP-8 设备包生产（大厅主机首台开产）

> 适用账号：03 线。前置：23-A；依据：hhall-mainframe/02_PDP8.md（你线预研）+ 01 线 SIMH 网关登记（simh-pdp8 已注册，二进制就位即真跑）。
> 目标：把"大型机/小型机厅"第一台正式做成内容包。

## 一、交付物（`D:\work\03\repo\content\pdp8\`）

按 02 线 v0.2.1 规范生产完整包：
1. `meta.json`（spec_version 0.2；era/localized 正确）；
2. `runtime.json`（demo_mode 起步；display 参数取自 02_PDP8.md 技术档案——真实 PDP-8 面板无 CRT，主 display=indicator_lamps；input_map 覆盖典型操作：exam/dep/load_addr/start/continue；全部 key 合法）；
3. `assemblies/`（面板、机体、核心内存机架 3.2KW、I/O 扩展架——**占位盒 glTF，节点名=node_id**，真实尺寸按资料写进注释）；
4. `annotations/annotations.json`（面板每旋钮/开关的 Inspect 文案 ≥30 条，C1 百科入口）；
5. `encyclopedia.md` 百科卡（≥2500 字，同你线体例）；
6. `THIRD_PARTY.md`（三件套齐全）。

## 二、硬件验收

跑 02 线 validate → **FAIL 0** 日志原文；占位盒尺寸与 02_PDP8.md 档案表对照表（逐条目）。

## 三、消耗条款

组件文案绝不空占位（占位盒只指几何，文案必须成品级）；≥2 轮迭代记录；不改他线文件。

## 四、完成报告（`docs/TASK-23B_完成报告.md`）

含 TASK-23 两份总收尾；尺寸对照表；与 SIMH 真跑路径的衔接说明（哪一步等二进制）；开放问题。