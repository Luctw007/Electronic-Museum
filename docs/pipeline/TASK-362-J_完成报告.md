# TASK-362-J 完成报告（schema 0.3 落地复核卡）

> 任务：TASK-362-J（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/schema0.3落地复核_362J.md`（新增，实测 **1752 字节**）：schema 四项核对、validate.py 消费点、media 搁置保持、95 包零回归、与落地说明一致性、结论。

## 二、验收证据（实测）

```
schema0.3落地复核_362J.md = 1752 字节
device_spec.schema.json = 15701 字节（与 357-J 一致）
title=DeviceSpec v0.3；spec_version enum ["0.2","0.3"]；meta.firmware_refs 可选
validate.py R-071 第 841-843 行：spec_version in ("0.2","0.3")
verify_all --daily --cache → 104/104 通过、RC=0
新增 atari-800 spec_version=0.2 过闸（validate 78 条 PASS 78/FAIL 0）
```

## 三、遗留/未做

1. 「media 声明字段」仍搁置（342-S 裁决），未落地；
2. 未改 schema、未改 validate.py、未反向破坏存量包；
3. 未推动任何包从 0.2 升级到 0.3（enum 兼容即可）；
4. 347-T 遗留第 6 条维持关闭，无新增待定项。

## 四、漂移回写

任务书要求复核落地状态，实测 95 包全部 spec_version=0.2、schema 支持 0.2/0.3 双值；357-J 的 94 包随 Atari 800 入闸更新为 95 包，其余无漂移。
