# TASK-362-F 完成报告（firmware_refs 字段收尾复核卡）

> 任务：TASK-362-F（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/firmware_refs收尾复核_362F.md`（新增，实测 **1931 字节**）：schema 四项核对、validate.py 消费点、95 包字段使用面、media 搁置保持、95 包兼容、剩余缺口 0。

## 二、验收证据（实测）

```
firmware_refs收尾复核_362F.md = 1931 字节
schema device_spec.schema.json = 15701 字节（未变）
validate.py R-071：spec_version in ("0.2","0.3")（第 841-843 行）
95 包 grep firmware_refs → 0 命中（含新增 atari-800）
verify_all --daily --cache → 104/104 通过、RC=0
```

## 三、遗留/未做

1. firmware_refs 仍为可选未使用字段，无包启用（Atari 800 固件红线写在 THIRD_PARTY.md）；
2. media 声明字段维持「搁置」（342-S 裁决）；
3. 未改 schema、未改 validate.py、未改任何内容包；
4. 固件实体的许可与来源核实仍属各包 THIRD_PARTY 职责。

## 四、漂移回写

任务书要求「复核收尾状态」，实测剩余缺口为 0；按当前 95 包/104 门禁登记（较 357-F 的 94 包新增 Atari 800），无其它漂移。
