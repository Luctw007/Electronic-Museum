# schema spec_version 0.3 落地说明（firmware_refs + 迁移策略 + 影响面）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-347-H（02 线）。定位：把 342-S 评审结论落地为 schema spec_version 0.2→0.3，说明影响面与迁移策略。

---

## 一、schema 改动 diff 摘要

| 项 | 改前（v0.2） | 改后（v0.3） |
|---|---|---|
| title | `DeviceSpec（… v0.2）` | `DeviceSpec（… v0.3）` |
| meta.spec_version | `const: "0.2"` | `enum: ["0.2", "0.3"]`（0.2 存量包向后兼容） |
| meta.firmware_refs | 无 | 新增（可选）：`[{name, hash, url, license_note}]`，name 必填、hash/url/license_note 可选，url 须 http/https |
| $defs.firmware_ref | 无 | 新增（清单级引用四要素，additionalProperties:false） |

- **media 声明字段搁置不落地**（342-S 已裁决；media:none 语义走 R-092 + runtime.media_hint，不依赖新字段）。
- validate.py：R-071 由 `spec_version=="0.2"` 改为 `in ("0.2","0.3")`；firmware_refs 形态由 R-002 全量 schema 校验自动覆盖（meta.properties 已挂 $ref）。

## 二、影响面评估

| 影响面 | 结论 |
|---|---|
| additionalProperties:false 拦截 | meta/runtime 均 false；firmware_refs 已加入 meta.properties（+$defs），旧包无此字段不触发额外校验；若旧包误带 firmware_refs 也会被正确校验 |
| 存量 93 包兼容 | **零改动兼容**——spec_version enum 保留 "0.2"，93 包全部 spec_version=0.2 仍过闸（verify_all 102/102 实测） |
| validate.py 校验点 | R-071（spec_version ∈ {0.2,0.3}）+ R-002（firmware_refs 形态经 schema 自动校验，四要素类型/url 正则） |
| firmware_refs 与 BIOS/ROM 红线对齐 | 清单级引用（名称/哈希/来源 URL/许可分档）、不进仓不下载，对应 347-F v0.6.4-03 |

## 三、迁移策略

- **spec_version 0.2 → 0.3**：新包可声明 `spec_version: "0.3"`；存量 93 包保持 "0.2" 无需改动，二者均通过 R-071 与 R-002。
- 新包如需声明内置固化固件清单，在 meta 层加 `firmware_refs` 数组（可选）。

## 四、红线自查

只改 schema + validate.py（未改 R-092 判定逻辑）；media 声明字段不落地（342-S 已裁决搁置）；未反向破坏存量包校验（verify_all 102/102）；只改 02 目录。
