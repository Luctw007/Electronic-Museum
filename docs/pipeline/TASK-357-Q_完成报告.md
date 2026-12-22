# TASK-357-Q 完成报告（registry 缺条目复核卡）

> 任务：TASK-357-Q（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/registry缺条目复核_357Q.md`（新增，实测 **1985 字节**）：34 条现状核对（347-I 补录 4 条）、缺条目复查、目录 id 侧（850 待补录）、结论、红线自查。

## 二、验收证据（实测）

```
registry缺条目复核_357Q.md = 1985 字节
emulators_registry.json → 34 条（openmsx/simh-hp2100/simh-nova/simh-altair-8800 在册）
7 个 manifest 对应模拟器均在 registry
M-MP-000172 未在目录/registry 命中
id_registry --report → 台账 1583 条
catalog_ref_check → REF-01~04 全 0；FAIL 0
```

## 三、遗留/未做

1. BlackBerry 850（M-MP-000172）目录 id 未登记——属 01 线登记 + 03 线补录，不属模拟器 registry 缺口；
2. 未改 emulators_registry.md/json、未改 registry.jsonl；
3. 未注册槽位、未建 manifest；
4. 第三批四台仍预留态，registry 已覆盖、无需补录。

## 四、漂移回写

任务书要求「登记缺失/新增」，实测模拟器 registry 无缺失、无新增（34 条不变）；唯一未闭环为目录侧 850 补录，已在文中单列，避免与模拟器 registry 混同。
