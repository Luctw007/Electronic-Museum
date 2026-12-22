# TASK-357-F 完成报告（firmware_refs 字段收尾复核卡）

> 任务：TASK-357-F（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/firmware_refs收尾复核_357F.md`（新增，实测 **2359 字节**）：schema 现态逐项核对、validate.py 消费点（R-071 第 841-843 行）、字段使用面实测（94 包 grep 命中 0）、media 搁置保持、94 包零回归、剩余缺口 0。

## 二、验收证据（实测）

```
firmware_refs收尾复核_357F.md = 2359 字节
schema device_spec.schema.json = 15701 字节（未变）
validate.py R-071：spec_version in ("0.2","0.3")（第 841-843 行）
03/05 content grep firmware_refs → 0 命中（字段就位但未使用）
verify_all --daily --cache → 103/103 通过、RC=0
```

## 三、遗留/未做

1. firmware_refs 为可选字段，94 包均未声明，本轮未推动任何包启用（无真实固件清单需求）；
2. media 声明字段维持「搁置」（342-S 裁决），未落地；
3. 未改 schema、未改 validate.py、未改任何内容包；
4. 固件实体的许可与来源核实仍属各包 THIRD_PARTY 职责，本卡不代核。

## 四、漂移回写

任务书要求「登记剩余缺口」，实测剩余缺口为 0；任务书未预设包数，按实测 94 包/103 门禁登记，无其它漂移。
