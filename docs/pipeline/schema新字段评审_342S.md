# 内容包 schema 新字段评审稿 342S（media 声明 + 固件清单级字段，不改 schema）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-342-S（02 线）。定位：对 device_spec.schema.json 候选新字段（media 声明、固件清单级字段）做评审，产出评审稿供统筹裁决。**只评审不改 schema、不改 validate.py，评审结论不得自动生效。**

---

## 一、母本现状（字段原文摘录）

- `device_spec.schema.json`：draft 2020-12，title「DeviceSpec（… v0.2）」。
- `runtime.media_hint`：`{"type":"string","enum":["none","cartridge","disk","firmware","tape","cd_rom","floppy"]}`。
- `runtime.bios_required`：`{"type":"boolean"}`；`runtime.bios_guide_url`：`{"type":["string","null"]}`。
- `meta` / `runtime` 均 `additionalProperties:false`。

## 二、候选字段评审

### 候选① media 声明字段

| 项 | 内容 |
|---|---|
| 字段名 | `meta.media`（可选，localized 或 string）——或扩展 `runtime.media_hint` 枚举 |
| 位置 | meta 层（声明性）或 runtime 层（运行时） |
| 类型/枚举 | string 或 `{zh,en}`；枚举 `none/cartridge/disk/firmware/tape/cd_rom/floppy`（或加 `无介质` 中文值） |
| 理由 | 对齐 342-E「无介质声明」形态——dial-up-modem 先例 `media_hint=none` 的显式声明化 |
| 风险 | `additionalProperties:false` 会拦截新字段 → 需同步放行；与 runtime.media_hint 语义重叠 |
| 与 342-F 关系 | **断言先行、不依赖 schema 新字段**——342-F R-092 已落地，读 `runtime.media_hint=="none"` 判定，无需 meta.media 新字段 |
| 裁决建议 | **建议搁置**（runtime.media_hint 已覆盖，R-092 断言已落地；meta.media 新增属冗余，暂不引入） |

### 候选② 固件清单级字段（firmware_refs）

| 项 | 内容 |
|---|---|
| 字段名 | `firmware_refs`（候选，数组） |
| 位置 | meta 层或 runtime 层 |
| 类型 | `firmware_refs: [{name, hash, url, license_note}]`（name 必填，hash/url/license_note 可选） |
| 理由 | 对齐 BIOS/ROM 红线「只清单级引用、不进仓不下载」——掌机/通讯设备内置固化固件（game-and-watch/game-gear 等）需清单级引用四要素 |
| 风险 | `additionalProperties:false` 拦截 → 需放行；字段落地后 validate.py 需新增 R-093+ 校验点 |
| 与 342-E/342-H 关系 | 与 342-E 候选③（掌机 ROM 红线）、342-H（GSM 世代，固件只清单级引用）联动 |
| 裁决建议 | **建议采纳（待定）**——先例已存在（掌机包 THIRD_PARTY 已按清单级引用），但字段落地依赖 342-E 候选③裁决，建议与增补章同步收口 |

## 三、影响面评估表

| 影响面 | 内容 |
|---|---|
| additionalProperties:false 拦截 | meta/runtime 均 false，任何新字段须先放行（否则存量包若带新字段会 R-002/R-003 失败） |
| 版本迁移策略 | spec_version **0.2 → 0.3 候选**（若采纳新字段）；迁移时旧包 spec_version 0.2 零改动，新包可声明 0.3 |
| 存量 93 包兼容 | 新字段均为**可选**，存量包不带新字段仍过闸（零改动兼容） |
| taxonomy/目录联动 | media_class 字段与目录 media_class 字段同源（v0.6.1 推定规则）；firmware_refs 与 THIRD_PARTY 清单级引用同构 |
| validate.py 校验点 | 若采纳：新增 R-093（firmware_refs 四要素格式）+ R-092（已落地，media:none 声明） |

## 四、裁决建议汇总

| 候选 | 结论 | 理由 |
|---|---|---|
| ① media 声明字段 | **建议搁置** | runtime.media_hint 已覆盖 + 342-F R-092 已落地，新增冗余 |
| ② firmware_refs | **建议采纳（待定）** | 掌机/通讯固件清单级引用有真实先例，但落地依赖 342-E 候选③裁决，与增补章同步收口 |

## 五、验收证据

```
① 评审稿含影响面评估表（validate.py 消费点、旧包兼容、迁移策略）。
② validate.py content/test-device → 总计 54 条：PASS 54，FAIL 0（证明未改 schema、基线未破坏）。
③ 贴 schema 字段原文：media_hint/bios_required/bios_guide_url 定义行（见上）。
```

## 六、红线自查

不改 device_spec.schema.json、不改 validate.py；评审结论不得自动生效；只改 02 目录；零联网零下载。
