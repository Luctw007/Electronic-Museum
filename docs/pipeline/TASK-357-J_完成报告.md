# TASK-357-J 完成报告（schema 0.3 落地复核卡）

> 任务：TASK-357-J（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/schema0.3落地复核_357J.md`（新增，实测 **1997 字节**）：schema 现态四项核对、validate.py 消费点、media 搁置保持、94 包零回归、与 347-H 落地说明一致性、结论。

## 二、验收证据（实测）

```
schema0.3落地复核_357J.md = 1997 字节
device_spec.schema.json = 15701 字节（与 352-J 一致）
title=DeviceSpec v0.3；spec_version enum ["0.2","0.3"]；meta.firmware_refs 可选
validate.py R-071 第 841-843 行：spec_version in ("0.2","0.3")
verify_all --daily --cache → 103/103 通过、RC=0
抽样 amstrad-cpc464 PASS 66/FAIL 0；manchester-baby PASS 129/FAIL 0
```

## 三、遗留/未做

1. 「media 声明字段」仍搁置（342-S 裁决），未在本轮落地；
2. 未改 schema、未改 validate.py、未反向破坏存量包；
3. 未推动任何包从 0.2 升级到 0.3（无强制迁移，enum 兼容即可）；
4. 347-T 遗留第 6 条维持关闭，无新增待定项。

## 四、漂移回写

任务书「登记字段覆盖」按实测：94 包全部 spec_version=0.2，schema 支持 0.2/0.3 双值；352-J 的 93 包数字随 amstrad-cpc464 入闸更新为 94 包，其余无漂移。
