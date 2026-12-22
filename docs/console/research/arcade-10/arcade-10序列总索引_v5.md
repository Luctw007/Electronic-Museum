# arcade-10 序列总索引 v5

> 任务 TASK-345-D（05 线）· 完成日期：2026-12-05 · **另存 v5，不改 v4**。
> 性质：**纯索引**——集中登记 arcade-10 序列已产出全部卡片与产包 done 实测清单（G-AC 前缀）；**不产包、不建模、不改 jsonl、不下载任何东西**。
> 变更：在 v4 基础上补登 345 轮两卡（街机基板谱系续_345H、街机展签资材增量_345O），done 实测滚动复核 **G-AC 17 台不变**。

---

## 一、参数 / 键位卡登记

| 卡片 | 任务 | 完成日期 | 内容要点 |
|---|---|---|---|
| 街机10台_参数卡_v1.md | 157 | 2026-11-06 | 10 台街机基板参数（敏感值标需核实，不下载 ROM/BIOS） |
| 街机控台键位增量表_v1.md | 170-B | 2026-11-08 | 10 台街机控台键位增量，与 runtime input_map 对照 |

## 二、巡检 / 建模 / 准备卡登记

| 卡片 | 任务 | 完成日期 | 内容要点 |
|---|---|---|---|
| 街机目录planned巡检_v1.md | 295-J | 2026-11-24 | G-AC planned 现状 + 候选分组（250 条） |
| 街机基板线建模任务卡_v1.md | 305-M | 2026-11-25 | CPS-1 / System 16 建模任务卡 + FR-E3 |
| 街机经典名作框体产包准备卡_v1.md | 305-N | 2026-11-25 | Pac-Man 框体产包准备卡 |
| CPS-1基板产包准备卡_v1.md | TASK-330-B | 2026-11-28 | CPS-1 产包字段清单 + FR-E3 |
| SegaSystem16基板产包准备卡_v1.md | TASK-330-D | 2026-11-28 | System 16 产包字段清单 + FR-E3 |
| CPS-2基板产包准备卡_v1.md | TASK-335 | 2026-11-30 | CPS-2 产包字段清单 + FR-E3 |
| SegaNaomi基板产包准备卡_v1.md | TASK-335 | 2026-11-30 | Naomi 产包字段清单 + FR-E3 |

## 三、预研卡登记

沿用 v4 全部预研卡（Donkey Kong/Galaga、Frogger/Ms. Pac-Man、Centipede、Asteroids、Tempest、Missile Command、Defender、Q*bert 框体低模样板预研卡 v1×8 张）。

## 四、345 轮新增两卡登记

| 卡片 | 任务 | 完成日期 | 内容要点 |
|---|---|---|---|
| 街机基板谱系续_345H.md | 345-H | 2026-12-05 | 已产包 5 台基板之外 52 台基板清单级分组登记（Capcom/Sega/Namco/其他，FR-E3 逐组标注） |
| 街机展签资材增量_345O.md | 345-O | 2026-12-05 | Defender×2 / Q*bert×2 / Missile Command×1 共 5 条展签文案资材 |

## 五、产包 done 实测（G-AC 前缀 17 台，不变）

> 以目录 `catalog/游戏机与手持大类_目录_v2.jsonl` 实扫为准（2026-12-05），逐台 device_id；本轮 **17 台不变**：

space-invaders-arcade（G-AC-000002）、asteroids-arcade（G-AC-000004）、pac-man-arcade（G-AC-000005）、centipede-arcade（G-AC-000006）、missile-command-arcade（G-AC-000007）、defender-arcade（G-AC-000008）、donkey-kong-arcade（G-AC-000009）、frogger-arcade（G-AC-000010）、tempest-arcade（G-AC-000011）、galaga-arcade（G-AC-000012）、ms-pac-man-arcade（G-AC-000016）、qbert-arcade（G-AC-000017）——经典名作线 12 台；neo-geo-mvs（G-AC-000076）、cps1（G-AC-000077）、cps2（G-AC-000078）、sega-system16（G-AC-000080）、sega-naomi（G-AC-000087）——基板线 5 台。

## 六、分组与检索指引

沿用 v4：基板线（MVS/CPS-1/CPS-2/System 16/Naomi）+ 经典名作线（12 台）；检索按参数卡/键位表/巡检/建模任务/各基板准备卡/各预研卡分项定位。

## 七、v4 → v5 变更说明

1. 新增「345 轮新增两卡登记」表（街机基板谱系续_345H、街机展签资材增量_345O）。
2. done 实测滚动复核：G-AC 17 台不变（345 轮无新产包）。
3. v4 全量沿用，本卡另存 v5 不改 v4。

## 八、红线自查

纯索引，不产包、不建模、不改 jsonl、不下载任何东西；done 数（17 台）与 device_id 均以目录 jsonl 实扫为准；另存 v5 不改 v4；只改 05 目录。
