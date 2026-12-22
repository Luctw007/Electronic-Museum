# firmware_refs 字段收尾复核卡 357F（字段就位 + 零使用登记）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-357-F（02 线）。定位：滚动 352-F，复核 firmware_refs 字段收尾状态与剩余缺口。**只读复核，不改 schema、不改 validate.py、不改任何内容包。**

---

## 一、schema 现态复核（实测）

| 项 | 现态 | 结论 |
|---|---|---|
| title | `DeviceSpec（… v0.3）` | ✓ 未变 |
| meta.spec_version | `enum: ["0.2", "0.3"]` | ✓ 向后兼容 |
| meta.firmware_refs | 可选数组 `$ref #/$defs/firmware_ref`（清单级引用） | ✓ 就位 |
| $defs.firmware_ref | name 必填；hash/url/license_note 可选；url 须 http/https；additionalProperties:false | ✓ |

schema 文件 `content/schema/device_spec.schema.json` 实测 **15701 字节**（与 352-K 清单一致，未漂移）。

## 二、validate.py 消费点复核

- R-071：`m.get("spec_version") in ("0.2", "0.3")`（实测 validate.py 第 841-843 行）；
- firmware_refs 形态由 **R-002 全量 schema 校验自动覆盖**（meta.properties 挂 `$ref`），无独立断言编号；
- 352-F 结论「无新增断言编号」维持不变。

## 三、字段使用面实测（本轮新增登记）

对 03/05 线全部内容包 grep `firmware_refs`：**命中 0**（94 包均未声明该可选字段）。
结论：字段为「就位但未使用」的可选能力，不构成本轮缺口；后续有固化固件清单的包可直接启用。

## 四、media 声明字段「搁置」保持

media:none 语义仍走 R-092 + `runtime.media_hint`；27 个 media:none 包在 357-G 全量回归中全 PASS。
342-S「media 声明字段搁置」结论不回退。

## 五、存量 94 包兼容

spec_version enum 保留 "0.2"，94 包全部为 0.2，`verify_all --daily --cache` 实测 **103/103 通过、RC=0**，零回归。

## 六、收尾结论与剩余缺口

firmware_refs 落地完整、无残留待定；**剩余缺口：0**。与 347-F v0.6.4-03 掌机/手机固化 ROM 红线一致（只清单级引用、不进仓不下载）。

## 七、红线自查

未改 schema、未改 validate.py 判定逻辑；未改任何 03/05 线包；media 声明字段不落地（342-S 裁决保持）；只改 02 目录。
