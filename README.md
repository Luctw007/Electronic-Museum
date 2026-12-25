# Electronic Museum（箱庭电子博物馆）

> **一个开源的「虚拟电子设备博物馆」游戏** —— 用 3D 精确复刻人类电子计算史上有代表性的设备，让你能走近每一台机器、把它拆开到元器件、看懂它的原理，甚至**用开源模拟器让它真实运行起来**。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Godot](https://img.shields.io/badge/Godot-4.4-478cbf)
![Python](https://img.shields.io/badge/Python-3.10+-3776ab)
![Content Packages](https://img.shields.io/badge/Content-102%20packages-green)

---

## 目录

1. [项目是什么](#一项目是什么)
2. [核心特性](#二核心特性)
3. [技术栈](#三技术栈)
4. [目录结构](#四目录结构)
5. [当前进度与数据规模](#五当前进度与数据规模)
6. [快速开始](#六快速开始)
7. [设备内容包体系](#七设备内容包体系)
8. [模拟器与真跑](#八模拟器与真跑)
9. [一键门禁系统](#九一键门禁系统)
10. [贡献指南](#十贡献指南)
11. [建模与第三方模型引用](#十一建模与第三方模型引用)
12. [许可与红线](#十二许可与红线)
13. [路线图](#十三路线图)
14. [常见问题](#十四常见问题)

---

## 一、项目是什么

**Electronic Museum（箱庭电子博物馆）** 是一个 MIT 许可的开源独立游戏项目，目标是构建一座可以自由漫游的 3D 虚拟博物馆，展品是**人类电子计算史上的重要设备**——从第一台通用电子计算机 ENIAC、早期大型机/小型机（UNIVAC I、PDP-8、VAX-11）、70–90 年代的个人电脑（Apple II、IBM 5150、Commodore 64）、游戏机（Atari 2600、Famicom、Mega Drive、Game Boy），到手机（大哥大 DynaTAC 8000X、Nokia 3310）和家电外设（CRT 显示器、录像机、随身听）等。

与"看图片的百科"不同，这个项目的三个核心主张是：

1. **可拆解**：每一台设备都能从外壳一路拆到主板、元器件（L0 整机 → L1 子系统 → L2 板卡 → L3 元器件），并配原理说明；
2. **可运行**：设备不是静态摆设，而是通过开源模拟器（MAME / SIMH / Stella 等）**真实开机运行**；
3. **可漫游**：玩家在一个 3D 展厅里自由行走、环视、点选、触发解说与导览。

**所有内容与工程都由 AI 协作产出，由人工审查合入。** 项目的长期愿景是"开源共建"：设备内容包、目录条目、槽位（模拟器适配）都以标准化格式开放，社区任何人都能贡献一台新设备、一条新目录或一个新的模拟器适配。

---

## 二、核心特性

- 🏛️ **3D 展厅漫游**：第一人称自由行走 + 环视 + 展厅导航 + 传送门（Godot 4.4 实机跑通）。
- 🖱️ **点选与检视**：走近设备点选，弹出详情卡（名称 / 年代 / 厂商 / 原理简介）。
- 🔧 **拆解系统**：设备按 L0–L3 层级拆解，爆裂视图控制器（explode view）逐层展开。
- 📖 **图鉴（百科全书）**：全馆目录检索、条目卡详情、分类筛选。
- 🗣️ **解说与导览**：解说播放器 + 导览控制器（音频占位待填充）。
- 🎮 **模拟器真跑**：Python 设备网关拉起 MAME / SIMH / Stella 等真实后端，设备真的能开机。
- 🧩 **槽位系统（slots）**：Batocera 式槽位，模拟器注册 + 介质目录，即插即用、可扩展。
- ✅ **一键门禁**：`verify_all` 单命令全量验收（内容包 + 引擎 + 网关 + 目录一致性）。
- 📚 **1583 条三级分类目录**：registry 与目录零漂移，支撑万级设备规模。

---

## 三、技术栈

| 层 | 技术 | 说明 |
|---|---|---|
| **主引擎** | Godot 4.4（GDScript，MIT） | 展厅场景、点选、拆解、图鉴、解说、导览、启动自检 |
| **设备网关** | Python 3.10+（stdio 行式 JSON 事件协议 v2） | 网关主进程 + TCP 控制通道 + 模拟器后端进程管理 |
| **模拟器后端** | MAME / SIMH / Stella（独立子进程） | 苹果 II、PDP-8、Altair 8800、Nova、HP-2100、Atari 2600 |
| **内容格式** | JSON（meta/runtime）+ glTF（模型）+ Markdown（百科） | 设备包五件套规范 |
| **门禁/校验** | Python 自研工具链 | validate / model_check / audio_check / catalog / index / regress |
| **目录数据** | JSONL（三级分类 + registry 台账） | 1583 条，零漂移 |
| **版本控制** | Git + GitHub（CI 门禁化） | 代码零绝对路径，克隆开箱即用 |

---

## 四、目录结构

```
Electronic Museum/
├── engine/            # Godot 4 引擎工程（project.godot 在此，res:// 根）
│   ├── scenes/        #   主场景（main.tscn）
│   ├── scripts/       #   GDScript：展厅/点选/拆解/图鉴/解说/导览/网关客户端
│   └── content/       #   同步进来的设备内容包（res://content/）
├── gateway/           # Python 设备网关
│   ├── gateway.py     #   网关主进程（TCP 控制通道 + 后端进程管理）
│   ├── PROTOCOL.md    #   通信协议契约 v2（向下兼容 v1）
│   └── emulators/     #   模拟器后端适配（fake / mame / simh / stella）
├── scripts/           # 编排与门禁
│   ├── verify_all.py  #   ★ 一键全量验收（门禁入口）
│   ├── sync_content.py#   内容包 → engine/content 同步
│   ├── catalog_ingest.py # 目录数据聚合到 catalog/
│   ├── pkg_registry.py#   内容包注册表（数据驱动发现）
│   └── launch_*.py    #   真跑启动脚本族
├── tools/             # 内容包校验器工具链
│   ├── validate/      #   五件套校验（validate / model_check / audio_check / slot_check / catalog_check）
│   ├── index/         #   索引/台账（collect_index / id_registry / taxonomy / media_infer）
│   ├── migrate/       #   包格式迁移（migrate_package）
│   ├── regress/       #   全量回归（regress_all）
│   └── contrib_kit/   #   贡献者工具包构建
├── slots/             # 槽位系统（Batocera 式）
│   ├── emulators/     #   模拟器注册 manifest
│   └── media/         #   介质目录（ROM/卡带/磁盘，用户自备，永不入库）
├── catalog/           # 目录索引（catalog_ingest 聚合产物：manifest + 分片 jsonl）
├── content/           # ★ 设备内容包（102 台，规范五件套）
├── docs/              # 全部项目文档
│   ├── overview/      #   项目总览、需求基线、历史报告
│   ├── engineering/   #   工程侧文档（轮次记录）
│   ├── pipeline/      #   管线文档（规范/ROADMAP/CONTRIBUTING/许可台账/taxonomy）
│   ├── content/       #   内容侧文档（研究卡/百科/目录回填）
│   ├── experience/    #   体验侧文档（台本/用例/验收清单）
│   ├── console/       #   游戏机/外设侧文档（调研/生态索引）
│   └── history/       #   历史任务归档（2360 份）
├── contrib/           # 贡献指南资源（make_contrib_kit 产出）
├── licenses/          # 第三方许可台账
├── third_party/       # 用户自备的模拟器二进制（⚠️ 永不入库，见 .gitignore）
├── README.md          # 本文档
├── LICENSE            # MIT 许可
└── .gitignore         # 红线：二进制/ROM/第三方一律不进版本库
```

---

## 五、当前进度与数据规模

| 指标 | 数值 | 说明 |
|---|---|---|
| **设备内容包** | **102 台** | 全部通过门禁校验 |
| **镇馆之宝** | 30 台 | 全产包（ENIAC / Apple II / IBM 5150 / C64 / Atari 2600 / Famicom 等） |
| **研究卡** | 111 台 | 原理/拆解/百科文档 |
| **目录条目** | 1583 条 | 三级分类，registry 零漂移 |
| **门禁** | **111/111 全绿** | `verify_all --daily --cache` |
| **模拟器后端** | 7 个 | fake / simh-pdp8 / stella / mame-apple2 / simh-altair8800 / simh-nova / simh-hp2100 |
| **1.0 进度** | 约 74% | 路线图三里程碑中的"全馆"阶段 |

> **建模现状说明**：102 台设备包已具备完整的结构骨架（六件套 + 拆解部件划分），其中 5 台已有原创低模（PDP-8 / PDP-11 / Altair 8800 / Nova / HP-2100），Apple II 已接入第三方开源模型（dark_igorek，CC-BY），其余多为占位白模。精细建模（AI 出 80% 底稿 + 社区精修到 100%）与展厅环境建模是 1.0 阶段的内容侧主线，模型来源与许可详见 [§11 建模与第三方模型引用](#十一建模与第三方模型引用)。

---

## 六、快速开始

### 6.1 环境要求

- **Godot 4.4**（打开引擎工程用，[godotengine.org](https://godotengine.org) 免费下载）
- **Python 3.10+**（跑网关 / 门禁 / 工具链）
- 模拟器二进制（真跑才需要，**本仓库不随附**，用户自备放进 `slots/` 与 `third_party/`）

### 6.2 克隆仓库

```bash
git clone https://github.com/Luctw007/Electronic-Museum.git
cd Electronic-Museum
```

> 仓库**不含任何二进制/ROM/模拟器**（红线）。真跑设备需要你自备介质，见 [§8 模拟器与真跑](#八模拟器与真跑)。

### 6.3 跑一键门禁（验证一切正常）

```bash
python scripts/verify_all.py --daily --cache
```

预期输出 `结果：111/111 通过`。门禁包含：

| 步骤 | 检查内容 |
|---|---|
| m0 / m1b | 网关协议断言、内容包运行时自检 |
| slots | 槽位 manifest 一致性 |
| catalog | 目录摄取对账（24 片 / 1583 行） |
| catalog_ref | 目录 ↔ 内容包引用一致性（REF-01~04） |
| gd / gd_naming | Godot 符号自检 + 命名纪律 |
| budget | 设备预算断言 |
| gw_health | 网关健康探针 |
| pkg:*（102 步） | 每台设备包 validate 0 FAIL |

### 6.4 运行引擎（看展厅）

1. 用 Godot 4.4 打开 `engine/project.godot`；
2. 按下 F5（或点击"运行"）进入主场景；
3. WASD 移动 + 鼠标环视，走近设备点选，触发图鉴 / 拆解 / 解说。

### 6.5 运行设备网关（真跑链路）

```bash
python gateway/gateway.py --healthcheck   # 健康探针（rc=0 即健康）
python gateway/gateway.py                 # 启动网关主进程（TCP 控制通道）
```

---

## 七、设备内容包体系

每台设备是一个**标准化内容包**，放在 `content/<device-id>/` 下，遵循"五件套（+1）"规范：

| 文件 | 必需 | 说明 |
|---|---|---|
| `meta.json` | ✅ | 设备元数据（id / name / era / category / spec_version / 部件清单） |
| `runtime.json` | ✅ | 运行时配置（模拟器声明 / 槽位 / 拆解层级） |
| `assemblies/`（或 `meshes/`） | ✅ | glTF 模型（外壳 / 各部件 / 元器件） |
| `annotations/annotations.json` | ✅ | 部件标注（拆解视图的标注点） |
| `encyclopedia.md` | ✅ | 百科条目（原理 / 历史 / 技术细节） |
| `THIRD_PARTY.md` | ✅ | 第三方素材来源与许可声明（合规红线） |

**目录（catalog）↔ 内容包（content）↔ 台账（registry）三方一致性**由 `catalog_ref_check` 与 `catalog_ingest` 机器化保证，任何"目录里有但没包""包存在但目录没反链"都会被门禁挡下。

---

## 八、模拟器与真跑

设备网关通过 stdio 行式 JSON 事件协议（v2）与各模拟器后端通信，后端以**独立子进程**运行（进程隔离，规避 GPL 传染风险）。

当前已注册 7 个后端：

| 后端 | 模块 | 对应设备 | 状态 |
|---|---|---|---|
| fake | `gateway.emulators.fake_emulator` | 测试夹具 | ✅ 内置 |
| SIMH PDP-8 | `gateway.emulators.simh_pdp8` | PDP-8 | ✅ 已注册 |
| Stella | `gateway.emulators.stella` | Atari 2600 | ✅ 已注册 |
| MAME apple2 | `gateway.emulators.mame_apple2` | Apple II | ✅ 已注册 |
| SIMH Altair 8800 | `gateway.emulators.simh_altair_8800` | Altair 8800 | ✅ 已注册 |
| SIMH Nova | `gateway.emulators.simh_nova` | Data General Nova | ✅ 已注册 |
| SIMH HP-2100 | `gateway.emulators.simh_hp2100` | HP-2100 | ✅ 已注册 |

> ⚠️ **真跑需要用户自备介质**（ROM / 卡带 / 磁盘镜像 / 模拟器二进制），本仓库**绝不随附**（红线）。介质放进 `slots/media/`，二进制放进 `third_party/`，均为 `.gitignore` 排除项。

---

## 九、一键门禁系统

`scripts/verify_all.py` 是整个项目的**单一验收入口**，一条命令验证"引擎 + 网关 + 内容包 + 目录"四个层面的一致性。

```bash
python scripts/verify_all.py --daily --cache     # 最小回归集（日常）
python scripts/verify_all.py                     # 全量验收
python scripts/verify_all.py --only m0           # 只跑某一步
python scripts/verify_all.py --only pkg:apple-ii # 只校验某台设备
```

退出码：全部通过 `0`；任一失败 `1`。结果缓存写入 `docs/verify_last.json`。

---

## 十、贡献指南

本项目定位为**开源共建**。社区可在以下三个路径贡献（详见 `docs/pipeline/CONTRIBUTING.md`）：

1. **目录条目**：一行 JSONL，新增/纠错一条设备目录；
2. **内容包**：按五件套规范产出一台新设备的完整包；
3. **槽位**：为一个新模拟器写 manifest 适配。

**贡献前必读红线**（机器化强制，`CONTRIBUTING.md` + `.gitignore` 双保险）：
- ❌ ROM / BIOS / 版权软件 / 盗版模型 / 模拟器二进制 **永不进仓**；
- ✅ 第三方模型/素材须可商用许可（CC0 / CC-BY / CC-BY-SA / MIT），并回写 `THIRD_PARTY.md`。

---

## 十一、建模与第三方模型引用

设备模型遵循**三级来源优先级**（项目决策 #28 / #29 / #32）：**开源现成模型 > AI 生成（80% 底稿）> 人工精修兜底**。

### 11.1 已采用的第三方开源模型

| 设备 | 模型来源 | 作者 | 许可 | 状态 |
|---|---|---|---|---|
| Apple II | Sketchfab | dark_igorek | CC-BY 4.0 | ✅ 已接入 `content/apple-ii/meshes/`，按语义节点拆为 `case`（主机+键盘）/ `disk_ii`（双软驱）/ `monitor`（显示器）三部件 |

> **采用第三方模型的红线**：只取**可商用许可**（CC0 / CC-BY / CC-BY-SA / MIT）；NC / ND 许可仅限本地验证、绝不进仓；转化后必须把**来源 + 作者 + 许可**回写该设备包的 `THIRD_PARTY.md` 台账（机器化校验）。

### 11.2 AI 建模工具（80% 底稿）

AI 承担"从参考图到 80% 相似度底稿"的快速产出，再由人工/社区精修到 100%：

| 工具 | 运行方式 | 定位 |
|---|---|---|
| 腾讯混元 3D（Hy3D） | 网页 + API（云端，无需本地 GPU） | 主力：硬表面边缘清晰、中文友好、有免费额度 |
| Tripo | 网页 + API | 备选：拓扑干净、可压面数 |
| Meshy | 网页 + 插件 | 备选：生态最全、易接 Godot |

> 典型流程：多角度参考图 → AI 图生 3D 出底稿 → Blender 归一到真实尺寸 / 重拓扑 / 拆 UV → 导出 glTF/GLB 进 `content/` → 门禁 `model_check` 把关 → 开源后社区精修。

### 11.3 开源模型普查与验证清单

项目已对 30 台镇馆之宝做过**清单级普查 + 下载验证**（只登记、按红线下载），结果存于 `docs/`：

| 文档 | 内容 | 结论 |
|---|---|---|
| `docs/content/开源模型普查清单_计算机类_383B.md` | 24 台计算机类镇馆之宝逐台摸底 | 8 台可商用（Apple II / PET 2001 / IBM 5150 / Mac 128K / C64 / VAX-11/780 等） |
| `docs/console/开源模型普查清单_游戏机类_385B.md` | 8 台游戏机类镇馆之宝逐台摸底 | 5 台可直转（GitHub `tiansongyu/open-console-cad`，MIT 结构级 CAD） |
| `docs/content/开源模型下载验证_计算机类_393B.md` | 8 条可用条目下载核验 | 0 下载（Sketchfab 登录墙 + 无合格直链） |
| `docs/console/开源模型下载验证_游戏机类_395B.md` | MIT 仓库 open-console-cad 下载核验 | 7/10 文件完整（FreeCAD 装配体，须重拓扑） |

---

## 十二、许可与红线

- **本项目**：MIT License（见 `LICENSE`）。
- **第三方模拟器**（MAME / SIMH / Stella 等）：各自许可（多为 GPL/BSD），以**独立子进程隔离**运行，许可台账见 `docs/pipeline/` 与 `licenses/`。
- **红线（不可逾越）**：本仓库**不随附任何二进制、ROM、版权软件与介质**；所有模拟器二进制与介质由用户自备，`.gitignore` 机器化拦截（`**/third_party/`、`*.bin`、`*.rom`、`*.exe`、`*.iso` 等）。

---

## 十三、路线图

三里程碑（顺序关系，不承诺日期）：

| 里程碑 | 目标 | 完成判据 |
|---|---|---|
| **v0.1 demo** | 能走、能拆、能查的演示版 | 43 号清单三件套（实机 + 三台真跑 + 图鉴）全绿 |
| **v0.2 开源** | 社区可接手 | LICENSE 复核 + CONTRIBUTING 定稿 + contrib_kit + monorepo 上线 + issue 模板 |
| **v1.0 全馆** | 四厅齐备、镇馆之宝可跑 | 30 台镇馆之宝入馆 + 四厅台本齐 + 槽位 ≥5 真跑 |

完整路线图与任务量估算见 `docs/pipeline/ROADMAP.md`。

---

## 十四、常见问题

**Q：为什么 `third_party/` 是空的 / 克隆后没有模拟器？**
A：红线规定二进制永不进仓。你需要在本地自备模拟器二进制（放进 `third_party/`）和介质（放进 `slots/media/`），这些目录被 `.gitignore` 排除。

**Q：门禁跑不过某个 `pkg:*`？**
A：单独跑 `python tools/validate/validate.py content/<device-id>` 看具体 FAIL 项，按五件套规范补齐即可。

**Q：设备是"白模"还是"精模"？**
A：当前 102 台多为占位白模（结构骨架齐全），精细建模是 1.0 内容侧主线（AI 出 80% 底稿 + 社区精修）。

**Q：怎么贡献一台新设备？**
A：读 `docs/pipeline/CONTRIBUTING.md` 的三路径，照"内容包五件套"规范产出，跑 `verify_all` 通过后提 PR。

---

*箱庭电子博物馆 —— 让历史上的电子设备，在虚拟世界里重新开机。*
