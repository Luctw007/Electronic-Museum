# TASK-395-B_完成报告

> 任务 395-B（05 游戏机线）· 395 轮 · 完成日期：2026-12-10 · MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。

## 一、任务与目标

按决策 #32 两阶段口径，把 385-B 普查命中的 `tiansongyu/open-console-cad`（MIT）游戏机类 3D 模型下载到本地做质量验证（Atari2600 / Famicom / GameBoy / MegaDrive / SFC），产出「质量评估 + 可否直接转化」结论；只取 3D 几何，禁 ROM/BIOS/贴图。

## 二、执行动作

1. 用 GitHub API 读 `devices/<device>/output` 真实目录，核定文件名与字节数（**不猜文件名**）；发现 gameboy 无 `*_Console.step`，按实况取 `GameBoy_Handheld.step`。
2. **未 clone 全库**（2.3 GB）；按「raw 直链 + Range 续传」「git/blobs base64」「1 MB 分片 Range」三条通道逐台取 `*_Console.step` 与 `*_Complete.FCStd`，落 `//LUCTW/work/07/models-console-395B/<device>/`。
3. 对完整文件算 SHA256、做 zip/结构级校验：FCStd 内嵌 `.brp`、`Document.xml` 对象数；STEP 头部 schema、`MANIFOLD_SOLID_BREP`/`ADVANCED_FACE`/`CARTESIAN_POINT` 计数。
4. 写逐台质量评估、逐台结论（可直接转化 / 需重拓扑 / 暂不可用）与「对 07 线开闸建议」四节。

## 三、证据

- 交付物 `开源模型下载验证_游戏机类_395B.md`：**10,180 字节、汉字 1,405 字**。
- **下载 7/10 完整、64,975,800 字节**（全部通过「字节数 + git blob SHA-1」双证）；例：`GameBoy_Handheld.step` 15,472,642 字节，SHA256 `a958f8ea…4ea4dad`。
- 关键发现：raw 直链不可靠，改走 `cdn.jsdelivr.net/gh/...@main/`（≤20 MB，2.1 MB/s）一次成功 3 个文件，并可用树内 git SHA-1 反证文件未被篡改。
- FCStd 实测：atari2600 1,174 个独立实体 / 2,706 对象；famicom 1,124 / 2,620；megadrive 1,215 / 2,518；gameboy 684 / 1,512。
- STEP 实测（完整文件）：GameBoy 749 个 `MANIFOLD_SOLID_BREP` / 9,783 `ADVANCED_FACE`；MegaDrive 1,065 / 10,041，均为 AP214。
- 结论节选：「**无一台「可直接转化」**……必须重拓扑或强减面」。

## 四、遗留与未做

1. **3 个文件未完成**（约 147 MB）：atari2600 STEP 余 16.7 MB、famicom STEP 26.7 MB、sfc STEP 94.5 MB；后两者 >20 MB 被 CDN 拒收，raw 单链 12–35 KB/s 不可承受；**未编造成功**。
2. **FreeCAD 打开验证未做**（本机未确认安装），FCStd 只做结构级校验；重拓扑至 16–200 顶点属推断，未试样。
3. STEP 实为 AP214 B-rep，与任务书「CSG 实体」口径不符，已回写待统筹确认；两条通道（raw / blobs）均受代理限制，未尝试镜像站。
4. 未做：未下载 ROM/BIOS/贴图/预览图/图纸、未进 repo、未改 jsonl、未产包、未做 git；07 线开闸的三项 THIRD_PARTY 前置未落地。
5. 下载器脚本（`dl_big.py` / `dl_jsd.py` / `dl_gz.py` / `report.py`）与 `tree.json`、`logs/`、`chunks/` 缓存一并留盘，供 07 线续传复核。
6. 本轮未对模型做任何网格简化或格式转换，转化工作量（面数、拓扑）仅有量级实测与估计，无成品样例。

## 五、漂移回写

任务书要求交付 `D:/work/07/`，实际落 `//LUCTW/work/07/models-console-395B/`（按任务书表格的子目录名）；文件名与「5 台 × 2 文件」口径一致，gameboy 一台因目录无 `*_Console.step` 改用 `*_Handheld.step`，已在 §一 表格与卡内明写，属**已登记偏差**。
