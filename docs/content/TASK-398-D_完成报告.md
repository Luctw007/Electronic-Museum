# TASK-398-D 完成报告（398-D · 03 内容线）

> 任务：TASK-398-D｜线：03 内容线｜轮：398 轮｜日期：2026-12-24
> 交付物：`content/manchester-mark-1/` 五件套 + 目录 1 行回填
> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。

## 一、任务与目标
继续第四批试产下一台，五件套过闸，本轮产包仅 1 台。前置实读 `393轮总览.md`（第四批候选表：Manchester Mark 1 / IBM 701 / Palm III）与 `docs/pipeline/内容包与目录规范_v0.6.md`。其中 IBM 701 已由 393-C 产毕，余 Manchester Mark 1（计算机线）与 Palm III（通讯线）两台，本卡按「内容线（计算机类）」范围取前者。

## 二、执行动作
第四批候选余台为 Manchester Mark 1（`C-EC-000011`，计算机线）与 Palm III（`M-PD-000005`，通讯线不在本卡范围），取 **Manchester Mark 1**。参照 `hall-mainframe/20_ManchesterMark1产包口径卡.md` 与 ibm-701 样板：6 个装配体（manchester_mark1 根 + cpu_cabinet/williams_tube/drum_storage/console/tape_reader 五柜）、8 个元件、30 条注解（14 role + 16 flow），6 件网格由 box/棱柱拼装、手写 glTF buffer；参数只取研究卡 17_ManchesterMark1.md（S145–S146）与目录行，未取外部资料。另按交付物回填目录 1 行。口径卡六节骨架（era=1949、category=early-computer、media_hint=tape、sinks=indicator_lamps+speaker、emulator=none）逐条照落。

## 三、证据
包合计 40,645 字节，五件套齐备（meta.json、runtime.json、THIRD_PARTY.md、encyclopedia.md、annotations/annotations.json + assemblies/MESHES.md）。`validate.py` 实测「总计 80 条：PASS 80，FAIL 0」；`model_check.py` FAIL 0、WARN 0；`budget_check.py` 在 L2 预算内。百科 2,522 汉字；网格 88 顶点 / 132 三角面、纹理 0。目录 `C-EC-000011` planned→done，文件 171,283 → 171,329 字节（+46），505 行、BOM、CRLF 不变，逐行 json.loads 0 错误。

## 四、遗留与未做
Palm III 未产（通讯线）；目录 done 缺包 2 条（Apple II / IIe）未动；网格尺寸为建模值而非史实值，全部标「需核实」；本轮未跑全量门禁。百科初稿曾两度补写方达 2,522 字门槛，该过程已在报告与 MESHES.md 外另记，不重复铺陈。

## 五、漂移回写
口径卡写「6 件 glTF（含整机 manchester_mark1）」，本包按此落盘（根节点带 mesh_ref），与 ibm-701 的「whole 无 mesh」体例不同，已在 MESHES.md 口径说明里登记；百科初稿仅 1,673 汉字，经两轮补写至 2,522 字达标。

## 六、补充核对
逐项对照规范：meta.id `manchester-mark-1` 为合法 kebab-case、era=1949 落 1800–2100、spec_version=0.2；6 个装配体 parent/children 双向闭合、无环；8 个元件 assembly 字段全部指向存在装配体；30 条注解中 role 均含「在整机」（根豁免）且字数 20–200、flow 直接进装配体引用数组使孤儿为 0；runtime 与 meta.runtime 逐字节等价（R-004）。材质只用 baseColorFactor、无贴图无外部纹理，符合「原创自建」红线；THIRD_PARTY 只登记 Wikipedia 与 CHM 两条清单级引用并保留「未下载 ROM/纸带镜像」声明。

## 验收日志（不计入正文字数）

```text
validate.py content/manchester-mark-1 → 总计 80 条：PASS 80，FAIL 0
model_check.py → FAIL 0，WARN 0；目录 171283 → 171329 B（+46），505 行，BOM True，CRLF 505
```
