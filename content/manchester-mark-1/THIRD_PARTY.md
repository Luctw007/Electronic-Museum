# THIRD_PARTY.md — 第三方资产许可清册（manchester-mark-1）

> Manchester Mark 1 设备包（TASK-398-D 生产，03 内容线）。MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。
> 本包全部网格资产（`assemblies/*.gltf`，6 件）为 **03 线原创自建低模**（box / 低边数棱柱拼装，无外部模型、无贴图、纹理数 0），不含任何第三方二进制、模型、贴图或 ROM。
> 下表登记本包**引用为参考来源**的第三方资料（仅用于文案与技术参数的转述，非再分发资产）。

| 资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明 |
|---|---|---|---|---|---|
| Wikipedia — Manchester Mark 1 | 文档（索引） | CC | https://en.wikipedia.org/wiki/Manchester_Mark_1 | 2026-12-24 | 年份、定位、元件与后继，仅转述未复制原文 |
| Computer History Museum（馆藏页） | 文档（视觉参考） | 仅视觉参考 | https://www.computerhistory.org/ | 2026-12-24 | 仅作展陈形态参考，未取图、未下载 |
| manchester-mark-1/assemblies/*.gltf（自建低模 6 件） | 原创网格 | 原创 | — | 2026-12-24 | 03 线自建，非第三方资产 |
| manchester-mark-1/encyclopedia.md（百科正文） | 原创文案 | 原创 | — | 2026-12-24 | 03 线自撰，史实取自库内研究卡 17_ManchesterMark1.md |

## 声明

- 本包**未包含**任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为 03 线自建低模（盒体 + 低边数棱柱组合，单节点单网格，节点名 = `node_id`）。
- 上表第三方条目仅作**清单级引用**（文字转述 + 出处），**未下载**、未再分发任何受版权保护的图片、文本全文或二进制。
- **模拟器行**：**演示向为主。** Manchester Mark 1 无成熟开源模拟器（教学模拟器候选「需核实」），`runtime.emulator` 为 `"none"`，槽位预留，不下载任何模拟器二进制。
- **固件 / ROM 红线**：本包**未下载、未提供任何 ROM、BIOS、固件、纸带镜像或二进制**；Manchester Mark 1 系统软件与程序带镜像受版权保护，真跑前须单独走合规流程，用户按合规渠道自备，不入仓库。本包不随附、不内嵌、不缓存任何此类资产。
- 网格顶点与三角面为 03 线脚本实测值（整机底座 8 顶点 / 12 面，机柜 16 顶点 / 24 面级），`budget_check.py` 逐件可复核；纹理数 0。

---

> 复核：`python tools/validate/validate.py content/manchester-mark-1 | tail -3` → FAIL 0；R-091 三件套逐行合法。
