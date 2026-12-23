# THIRD_PARTY.md — 第三方资产许可清册（univac-1）

> UNIVAC I 设备包（TASK-193-A 生产，TASK-398-H 转产）。MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。
> 本包全部网格资产（`assemblies/*.gltf`，5 件）为 **03 线原创自建真实低模**（box / 低边数棱柱拼装，无外部模型、无贴图、纹理数 0），不含任何第三方二进制、模型、贴图或 ROM。
> 下表登记本包**引用为参考来源**的第三方资料（仅用于文案与技术参数的转述，非再分发资产）。

| 资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明 |
|---|---|---|---|---|---|
| Wikipedia — UNIVAC I | 文档（索引） | CC | https://en.wikipedia.org/wiki/UNIVAC_I | 2026-11-13 | 史实底稿与百科文案，仅转述未复制 |
| Computer History Museum — UNIVAC | 文档（视觉参考） | 仅视觉参考 | https://www.computerhistory.org/ | 2026-11-13 | 史实交叉核对，仅视觉参考 |
| univac-1/assemblies/*.gltf（自建真实低模 5 件） | 原创网格 | 原创 | — | 2026-12-24 | 03 线自建真实低模，替换 5 个占位盒，非第三方资产 |

## 声明

- 本包**未包含**任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为 03 线自建真实低模（盒体 + 低边数棱柱组合，单节点单网格，节点名 = `node_id`）。
- 上表第三方条目仅作**清单级引用**（文字转述 + 出处），**未下载**、未再分发任何受版权保护的图片、文本全文或二进制。
- **无成熟模拟器**：UNIVAC I 无广泛可用的开源模拟器，`runtime.emulator="none"` 为静态 + 动画演示的显式声明；SIMH 候选许可「需核实」，本包未内嵌、未下载任何二进制。
- **未下载任何磁带镜像 / 固件 / 二进制**：UNIVAC I 的软件与数据以金属磁带为载体，本包未下载、未再分发任何磁带镜像或固件（详见 `docs/research/hall-mainframe/11_UNIVAC1.md`）。
- 网格顶点与三角面为 03 线脚本实测值（中央处理机柜 16 顶点 / 24 面、磁带机 24 顶点 / 36 面级），`budget_check.py` 逐件可复核；纹理数 0。

---

> 复核：`python tools/validate/validate.py content/univac-1 | tail -3` → FAIL 0；R-091 三件套逐行合法。
