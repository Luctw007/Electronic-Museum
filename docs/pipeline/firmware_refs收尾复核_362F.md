# firmware_refs 字段收尾复核卡 362F（就位未使用 + 零缺口）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-362-F（02 线）。定位：滚动 357-F，复核 firmware_refs 字段收尾状态。**只读复核，不改 schema、不改 validate.py、不改任何内容包。**

---

## 一、schema 现态复核（实测）

| 项 | 现态 | 结论 |
|---|---|---|
| title | `DeviceSpec（… v0.3）` | ✓ 未变 |
| meta.spec_version | `enum: ["0.2", "0.3"]` | ✓ 兼容 |
| meta.firmware_refs | 可选数组 `$ref #/$defs/firmware_ref` | ✓ 就位 |
| $defs.firmware_ref | name 必填；hash/url/license_note 可选；url 须 http/https；additionalProperties:false | ✓ |

`schema/device_spec.schema.json` 实测 **15701 字节**（与 357-K 清单一致，无漂移）。

## 二、validate.py 消费点

- R-071：`spec_version in ("0.2","0.3")`（validate.py 第 841-843 行）；
- firmware_refs 形态由 R-002 全量 schema 校验自动覆盖，无独立断言编号。

## 三、字段使用面（含新增包）

95 包（含新增 Atari 800）grep `firmware_refs` → **命中 0**；Atari 800 的固件红线写在 THIRD_PARTY.md
（不下载/不随附 Atari OS/BASIC/卡带镜像），未启用该可选字段。字段状态维持「就位未使用」。

## 四、media 声明字段「搁置」保持

media:none 语义走 R-092 + `runtime.media_hint`；342-S 裁决不回退。

## 五、存量 95 包兼容

spec_version enum 保留 "0.2"，95 包全部 0.2，`verify_all --daily --cache` 实测 **104/104 通过、RC=0**，零回归。

## 六、收尾结论与剩余缺口

firmware_refs 落地完整、无残留待定；**剩余缺口：0**。

## 七、红线自查

未改 schema、未改 validate.py、未改任何 03/05 线包；media 声明字段不落地；只改 02 目录。
