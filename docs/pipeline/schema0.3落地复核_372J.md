# schema 0.3 落地复核卡 372J（98 包零回归）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-372-J（02 线）。定位：滚动 367-J，复核 schema 0.2→0.3 落地状态。**只读复核，不改 schema、不改 validate.py。**

---

## 一、schema 现态逐项核对（实测）

| 项 | 现态 | 结论 |
|---|---|---|
| title | `DeviceSpec（… v0.3）` | ✓ |
| meta.spec_version | `enum: ["0.2", "0.3"]` | ✓ |
| meta.firmware_refs | 可选数组 `[{name, hash, url, license_note}]`，url 须 http/https | ✓ |
| $defs.firmware_ref | name 必填、additionalProperties:false | ✓ |

schema 实盘 **15701 字节**（md5 `4ca776c86264f35646ff391dd92c732c`），与 362/367 一致，无漂移。

## 二、validate.py 消费点

- R-071：`spec_version ∈ {0.2, 0.3}`（validate.py 第 841-843 行）；
- R-002：firmware_refs 形态经 schema 自动校验；无新增断言编号。

## 三、media 声明字段「搁置」保持

media:none 语义走 R-092 + `runtime.media_hint`（342-S 裁决搁置）；本轮全量 none 包仍全 PASS（372-G）。

## 四、存量 98 包零回归

spec_version enum 保留 "0.2"，**98 包全部 spec_version=0.2**（含 03 线并行 atari-400 / atari-800xl / data-general-nova，均 0.2），
无 0.3 包、无缺失——`verify_all --daily --cache` 实测 **107/107 通过、RC=0**。

逐包扫描：03 线 38 包 + 05 线 60 包 = 98 包，spec_version 命中 "0.2" 计 98、"0.3" 计 0、缺失 0。

## 五、与 347-H 落地说明一致性

`schema_spec_0.3落地说明.md`（2420 字节）的 diff 摘要/影响面/迁移策略与 schema 现态一致。

## 六、结论

schema 0.3 落地完整、零回归、无残留待定——347-T 遗留第 6 条维持关闭；0.3 升级窗口未触发（无包主动升 0.3）。

## 七、红线自查

未改 schema、未改 validate.py；media 声明字段不落地；未反向破坏存量包校验；只改 02 目录。
