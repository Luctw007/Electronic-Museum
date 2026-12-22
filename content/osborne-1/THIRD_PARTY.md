# THIRD_PARTY.md — 第三方资产许可清册

> Osborne 1 设备包（TASK-378-B 生产）。本包全部网格资产（`assemblies/*.gltf`）为**原创占位盒**，不包含任何第三方二进制资产。
> 下列行登记本包**引用为参考来源**的第三方资料（用于文案与技术参数，非再分发资产）。

| 资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明 |
|---|---|---|---|---|---|
| Wikipedia — Osborne 1 | 文档（索引） | cc | https://en.wikipedia.org/wiki/Osborne_1 | 2026-12-09 | 机型史实与参数参考，仅转述未复制 |
| Wikipedia — Osborne Computer Corporation | 文档（索引） | cc | https://en.wikipedia.org/wiki/Osborne_Computer_Corporation | 2026-12-09 | 公司史与「奥斯本效应」脉络参考 |
| Wikipedia — CP/M | 文档（索引） | cc | https://en.wikipedia.org/wiki/CP/M | 2026-12-09 | CP/M 操作系统与 8 位软件生态参考 |
| Computer History Museum — Osborne | 文档（索引） | visual_reference_only | https://www.computerhistory.org/ | 2026-12-09 | 视觉参考，未取用任何图片 |

## 声明

- 本包未包含任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为原创占位盒（8 顶点 / 12 三角面）。
- 上表第三方条目仅作**清单级引用**（文字转述 + 出处），未下载、未再分发任何受版权保护的图片、文本全文或二进制。
- **模拟器行**：**静态 + 原理动画（演示向）。** Osborne 1 无广泛可用的专用开源模拟器；Z80/CP/M 通用模拟器仅可部分覆盖，许可与成熟度一律【需核实】，`runtime.emulator` 为 `"none"`，槽位 reserved 预留，不下载二进制。

## 固件/ROM/镜像红线

- 本包**不下载、不随附、不内置**任何 Osborne 1 系统 ROM、CP/M 系统盘、捆绑软件（WordStar / SuperCalc / dBase II 等）磁盘镜像或模拟器二进制。
- 如需真跑，须由使用者按合规渠道自备系统镜像并自行承担授权责任；「可玩」建议用自研复刻程序（开合机构动画 + 双软驱工作流演示）承载，不依赖原机镜像。
- 整机尺寸、重量、Z80 主频、内存容量、软驱容量、CRT 字符行列、捆绑软件清单等参数凡未取得权威来源者，均已在 meta.json / encyclopedia.md 中标注「需核实」，不编造精确值。
