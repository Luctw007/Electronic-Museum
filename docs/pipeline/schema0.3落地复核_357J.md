# schema 0.3 落地复核卡 357J（94 包零回归）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-357-J（02 线）。定位：滚动 352-J，复核对 347-H 落地的 schema 0.2→0.3 的独立复核。**只读复核，不改 schema、不改 validate.py。**

---

## 一、schema 现态逐项核对（实测）

| 项 | 现态 | 结论 |
|---|---|---|
| title | `DeviceSpec（… v0.3）` | ✓ |
| meta.spec_version | `enum: ["0.2", "0.3"]`（0.2 存量向后兼容） | ✓ |
| meta.firmware_refs | 可选数组 `[{name, hash, url, license_note}]`，url 须 http/https | ✓ |
| $defs.firmware_ref | name 必填、additionalProperties:false | ✓ |

schema 实盘 **15701 字节**，与 352-J 一致，无漂移。

## 二、validate.py 消费点核对

- R-071：`spec_version ∈ {0.2, 0.3}`（实测 validate.py 第 841-843 行）；
- R-002：firmware_refs 形态经 schema 自动校验（meta.properties 挂 `$ref`）；
- 无独立新断言编号，与 352-F/357-F 结论一致。

## 三、media 声明字段「搁置」保持

media:none 语义走 R-092 + `runtime.media_hint`，不依赖新字段（342-S 裁决搁置、未落地）；27 个 none 包全 PASS（357-G）。

## 四、存量 94 包零回归

spec_version enum 保留 "0.2"，94 包全部 spec_version=0.2 仍过闸——`verify_all --daily --cache` 实测
**103/103 通过、RC=0**；抽样 amstrad-cpc464（66 条 PASS 66/FAIL 0）、manchester-baby（129 条 PASS 129/FAIL 0）。

## 五、与 347-H 落地说明一致性

`schema_spec_0.3落地说明.md`（2420 字节）的 diff 摘要/影响面/迁移策略与 schema 实际现态一致。

## 六、结论

schema 0.3 落地完整、零回归、无残留待定——347-T 遗留第 6 条维持关闭。

## 七、红线自查

未改 schema、未改 validate.py；media 声明字段不落地；未反向破坏存量包校验；只改 02 目录。
