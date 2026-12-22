# THIRD_PARTY.md — 第三方资产许可清册

> Atari 800XL 设备包（TASK-368-B 生产）。本包全部网格资产（`assemblies/*.gltf`）为**原创占位盒**，不包含任何第三方二进制资产。
> 下列行登记本包**引用为参考来源**的第三方资料（用于文案与技术参数，非再分发资产）。

| 资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明 |
|---|---|---|---|---|---|
| Wikipedia — Atari 8-bit computers | 文档（索引） | cc | https://en.wikipedia.org/wiki/Atari_8-bit_computers | 2026-12-08 | 家族参数参考，仅转述未复制 |
| Wikipedia — Atari 800XL | 文档（索引） | cc | https://en.wikipedia.org/wiki/Atari_800XL | 2026-12-08 | 机型史实与规格参考，仅转述未复制 |
| Computer History Museum — Atari | 文档 | visual_reference_only | https://www.computerhistory.org/ | 2026-12-08 | 视觉参考索引，未下载未粘贴 |
| Atari800 — Atari 8 位模拟器（候选） | 软件 | licensed | https://github.com/atari800/atari800 | 2026-12-08 | 候选运行方案，许可与成熟度需核实，未内嵌二进制 |
| Altirra — Atari 8 位模拟器（候选） | 软件 | licensed | https://www.virtualdub.org/altirra.html | 2026-12-08 | 候选运行方案，许可与成熟度需核实，未内嵌二进制 |

## 声明

- 本包未包含任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为原创占位盒（8 顶点 / 12 三角面）。
- 上表第三方条目仅作**清单级引用**（文字转述 + 出处），未下载、未再分发任何受版权保护的图片、文本全文或二进制。

## 固件/ROM/镜像红线

- 本包**不下载、不随附、不内置**任何 Atari OS ROM、BASIC ROM、卡带镜像或模拟器二进制。
- 如需本地运行模拟器（候选 Atari800/Altirra，许可与成熟度均需核实），须由使用者自备合法 ROM 与卡带镜像，并自行承担授权责任。
- 接口面板针脚与信号定义、主机尺寸、全行程键盘细节、PBI 接口电气规格、调色板与音频通道细节等参数凡未取得权威来源者，均已在 meta.json / encyclopedia.md 中标注「需核实」，不编造精确值。
