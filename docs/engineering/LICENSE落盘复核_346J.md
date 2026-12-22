# LICENSE 落盘复核 346J（docs/LICENSE落盘复核_346J.md · TASK-346-J）

> TASK-346-J 交付。复核 341-H 产出：主仓库 repo/LICENSE（MIT 全文）落盘与许可声明口径正确。

## ① LICENSE 落盘核查

- `D:\work\01\repo\LICENSE` 存在（1119 B）；MIT 标准三部分（版权与许可声明 / 授予条款 / 免责声明）齐备。
- 版权行原文：`Copyright (c) 2026 箱庭电子博物馆（Diorama Computer Museum）项目作者`——与仓内 gw/scripts 文件头 MIT 头一致。

## ② 许可声明说明复核

- 「MIT 主体」口径：01 线自研代码（gateway.py、scripts 工具、godot/scripts 引擎脚本）均 MIT——与 `许可声明说明_341H.md` §② 无漂移。
- 「GPL 模拟器进程隔离接入防传染」口径：GPL 系模拟器（MAME/SIMH/Stella）独立子进程 + stdio 行式 JSON、不链接不内嵌（ADL D1）——与 §③ 无漂移。

## ③ 第三方许可记录核对

- licenses/ 三份齐：MAME.md（GPLv2+/BSD-3-Clause 需核实）、SIMH.md（自定需核实）、Stella.md（GPL-2.0 需核实），史实标注口径一致。

## ④ 结论

- LICENSE 已落盘、内容三部分齐、版权行一致；许可声明与三份许可记录无漂移。本卡不改任何代码。
