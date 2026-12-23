# TASK-398-H 完成报告（398-H · 03 内容线）

> 任务：TASK-398-H｜线：03 内容线｜轮：398 轮｜日期：2026-12-24
> 交付物：`content/univac-1/assemblies/`（5 件真实网格）+ `MESHES.md` + `THIRD_PARTY.md`
> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。

## 一、任务与目标
按 P0-B 顺位转产下一台，产出 assemblies 真实网格。前置实读 `393轮总览.md` §四.3（P0-B 余 eniac / univac-1）与 `占位盒转产方案_348O.md` §一 P0-B 清单、§2.0 G1–G7 流程。P0-B 五包为 eniac / system360 / cdc-6600 / cray-1 / univac-1，据 393 轮总览 §四.3 余 eniac 与 univac-1 两台。

## 二、执行动作
P0-B 余台为 eniac（只有 meshes/、目录名口径未定）与 univac-1（assemblies/ 五件、目录名已定、有研究卡 11_UNIVAC1.md），取 **univac-1**。按 348O G1–G7：保留 meta.json / runtime.json / annotations / encyclopedia 不动，用 box/棱柱自建 5 件真实低模替换占位盒（中央处理机柜 2 件、内存 2 件、磁带机 3 件、控制台 2 件、打印机 2 件），同步改写 MESHES.md 为真实网格说明、THIRD_PARTY.md 增原创行并声明真实网格。尺寸沿用 [S104] 与 11_UNIVAC1.md 定性描述，未引入外部资料。

## 三、证据
`validate.py content/univac-1` 实测「总计 78 条：PASS 78，FAIL 0」；`model_check.py` FAIL 0、WARN 0。5 件网格 88 顶点 / 132 三角面 / 8,741 字节，纹理 0。THIRD_PARTY.md 增「univac-1/assemblies/*.gltf（自建真实低模 5 件）｜原创网格｜原创」行，R-091 三件套逐行合法，R-090 节点名逐件对应。

## 四、遗留与未做
eniac 仍为占位盒（目录名口径未定、仅 meshes/，须先定目录名再转产）；P0-B 中 system360 / cray-1 / cdc-6600 在磁盘上仍为占位盒（与 393 轮总览叙述存在迁移漂移，已如实记录）；网格尺寸为建模值、全部「需核实」；未跑全量门禁。后续转产 eniac 前须先补 encyclopedia 与目录名口径、再走 G1–G7。

## 五、漂移回写
任务书「按 P0-B 顺位下一台」，据 393 轮总览 §四.3 取 univac-1；但实扫发现 system360 / cray-1 / cdc-6600 磁盘仍为占位盒，属新旧仓库迁移不一致，本卡在报告回写并提请统筹复核，转产顺位以统筹复核后的 P0-B 实况为准。

## 六、补充核对
转产只替换 5 件 glTF 与 2 份 md，未改 meta.json/runtime.json/annotations/encyclopedia，故五件套件数、装配层级、runtime 与 meta.runtime 等价性全部不变；尺寸表沿用 [S104] 与 11_UNIVAC1.md 定性描述，未把建模值当史实值展示。材质只用 baseColorFactor、无贴图无外部纹理，符合「原创自建」红线；THIRD_PARTY 的 Wikipedia/CHM 两条清单级引用保持原样未动，仅增 1 行原创网格声明。

## 验收日志（不计入正文字数）

```text
validate.py content/univac-1 → 总计 78 条：PASS 78，FAIL 0
model_check.py → FAIL 0，WARN 0；网格 88 顶点 / 132 面 / 8741 B，纹理 0
```
