# firmware_refs 字段收尾复核卡 352F（已采纳落地关闭）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-352-F（02 线）。定位：对 347-H 已落地的 firmware_refs 字段做收尾复核，确认 schema spec_version 0.3 与 validate.py 消费点已一致落地、media 声明字段维持「搁置」。**只读复核，不改 schema、不改 validate.py 判定逻辑。**

---

## 一、「已采纳」落地事实核对（schema 现态逐项）

| 项 | 现态（实测） | 结论 |
|---|---|---|
| title | `DeviceSpec（… v0.3）` | ✓ |
| meta.spec_version | `enum: ["0.2", "0.3"]`（0.2 存量向后兼容） | ✓ |
| meta.firmware_refs | 可选数组 `$ref #/$defs/firmware_ref`（清单级引用、不进仓不下载） | ✓ |
| $defs.firmware_ref | name 必填、hash/url/license_note 可选、url 须 http/https、additionalProperties:false | ✓ |

## 二、validate.py 消费点核对

- R-071：`m.get("spec_version") in ("0.2", "0.3")`（347-H 已改，实测第 841 行）。
- firmware_refs 形态由 **R-002 全量 schema 校验自动覆盖**（meta.properties 挂 `$ref`），**无独立新断言编号**。

## 三、media 声明字段「搁置」保持

media:none 语义仍走 R-092 + `runtime.media_hint`，不依赖新字段（342-S 已裁决搁置、347-H 未落地）。

## 四、存量 93 包兼容复核

spec_version enum 保留 "0.2"，93 包全部 spec_version=0.2 仍过闸（verify_all 102/102 实测）。

## 五、收尾结论

firmware_refs「已采纳」落地完整、无残留待定项；与 347-F v0.6.4-03 掌机固化 ROM 红线对齐（清单级引用、不进仓不下载）。

## 六、红线自查

未改 schema、未改 validate.py 判定逻辑；media 声明字段不落地（342-S 已裁决搁置）；未反向破坏存量包校验；只改 02 目录。
