# TASK-362-Q 完成报告（registry 缺条目复核卡）

> 任务：TASK-362-Q（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/registry缺条目复核_362Q.md`（新增，实测 **1737 字节**）：registry.jsonl 1583 / 模拟器 34 / 目录 1583 计数、模拟器缺条目复查、BlackBerry 850 状态专节、结论与红线自查。

## 二、验收证据（实测）

```
registry缺条目复核_362Q.md = 1737 字节
docs/catalog/registry.jsonl → 1583 条
emulators_registry.json → 34 条
目录 jsonl（03+05）→ 1583 行
M-MP-000172 / blackberry-850 → registry 与目录均 0 命中
```

## 三、遗留/未做

1. BlackBerry 850（M-MP-000172）**仍未入册**——待 01 线登记 + 03 线补录；
2. 未改 registry.jsonl、emulators_registry.md/json；
3. 未注册槽位、未建 manifest；
4. 第三批四台 registry 已覆盖，无补录需求。

## 四、漂移回写

任务书只问「850 是否已入 registry」，实测否（1583 条无该 id）；模拟器 registry 维持 34 条完整、无新增缺口，已据实回写。
