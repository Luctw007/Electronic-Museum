# THIRD_PARTY.md — 第三方资产许可清册

> Amstrad CPC 464 设备包（TASK-353-C 生产）。本包全部网格资产（`assemblies/*.gltf`）为**原创占位盒**，不包含任何第三方二进制资产。
> 下列行登记本包**引用为参考来源**的第三方资料（用于文案与技术参数，非再分发资产）。

| 资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明 |
|---|---|---|---|---|---|
| Wikipedia — Amstrad CPC | 文档（索引） | cc | https://en.wikipedia.org/wiki/Amstrad_CPC | 2026-12-07 | 综合参数参考，仅转述未复制 |
| CPCWiki — Amstrad CPC 技术资料 | 文档 | cc | https://www.cpcwiki.eu/ | 2026-12-07 | 技术参数与手册索引，仅转述未下载 |
| Amstrad CPC 464 用户手册 | 扫描件 | visual_reference_only | https://www.cpcwiki.eu/manuals/ | 2026-12-07 | 技术参数参考，未下载未粘贴 |
| Caprice32 — Amstrad CPC 模拟器 | 软件 | licensed | https://github.com/ColinPitrat/caprice32 | 2026-12-07 | 运行方案参考，未内嵌二进制 |

## 声明

- 本包未包含任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为原创占位盒（8 顶点 / 12 三角面）。
- 上表第三方条目仅作**清单级引用**（文字转述 + 出处），未下载、未再分发任何受版权保护的图片、文本全文或二进制。

## 固件/ROM/镜像红线

- 本包**不下载、不随附、不内置**任何 Amstrad CPC 464 的 Locomotive BASIC ROM、系统 ROM、磁带镜像、卡带镜像或模拟器二进制。
- 如需本地运行模拟器，须由使用者自备合法 ROM 与软件镜像，并自行承担授权责任。
- 扩展接口针脚与信号定义、显示器制式、电源电压电流等参数凡未取得权威来源者，均已在 meta.json / encyclopedia.md 中标注「需核实」，不编造精确值。
