# THIRD_PARTY.md — 第三方资产许可清册（ti99-4a）

> TI-99/4A 设备包（TASK-388-C 生产，03 内容线）。本包全部网格资产（`assemblies/*.gltf`）为**03 线原创自建低模网格**（5 件，合计 111 顶点 / 138 三角面，无贴图），不包含任何第三方二进制、模型、贴图或 ROM 资产。
> 下列行登记本包**引用为参考来源**的第三方资料（用于文案与技术参数转述，非再分发资产）。

| 资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明 |
|---|---|---|---|---|---|
| Wikipedia — TI-99/4A | 文档（索引） | cc | https://en.wikipedia.org/wiki/TI-99/4A | 2026-12-10 | 机型参数与年代，仅转述未复制 |
| Wikipedia — Texas Instruments TMS9900 | 文档（索引） | cc | https://en.wikipedia.org/wiki/Texas_Instruments_TMS9900 | 2026-12-10 | 16 位 CPU 架构参考 |
| Wikipedia — TMS9918 | 文档（索引） | cc | https://en.wikipedia.org/wiki/Texas_Instruments_TMS9918 | 2026-12-10 | 视频显示芯片与显存口径 |
| ti99-4a/assemblies/*.gltf（自建低模） | 原创网格 | 原创 | — | 2026-12-10 | 03 线自建，非第三方资产 |

## 声明

- 本包未包含任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为 03 线自建低模（盒体 + 低边数棱柱组合，无外部模型引用、无贴图）。
- 上表第三方条目仅作**清单级引用**（文字转述 + 出处），未下载、未再分发任何受版权保护的图片、文本全文或二进制。
- **模拟器行**：**演示向为主。** TI-99/4A 的仿真候选为 MAME 及其 TI-99 驱动，许可一律【需核实】，`runtime.emulator` 为 `"none"`（demo 通道起步），槽位预留，不下载二进制。
- **固件/ROM 红线**：TI-99/4A 的 GROM / 卡带 ROM 均属受版权保护内容，本包**未下载、未提供任何 ROM、BIOS 或镜像**；真跑时获取与授权单独走合规流程（详见 `docs/research/hall-personal/` 系列与 `hall-mainframe/48_*.md` 相邻体例）。
