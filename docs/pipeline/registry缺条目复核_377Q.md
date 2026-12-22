# registry 缺条目复核 377Q（BlackBerry 850）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-377-Q（02 线）。定位：复核 registry 缺条目状态，重点核对 BlackBerry 850（M-MP-000172）是否已入 registry。**只读统计，不改 registry / jsonl。**

## 一、registry 计数实测

```
registry lines 1583   blackberry 0
```

- `docs/catalog/registry.jsonl` 共 **1583 条**，与目录使用 1583、未使用 0 三者相等（377-H 佐证）；
- 关键字 `blackberry` 命中 **0 条**：BlackBerry 850 仍未入册。

## 二、850 状态链（跨轮滚动）

| 轮次 | 结论 |
|---|---|
| 343-B | 裁决案 A：定案入册，device_id=blackberry-850 |
| 352-Q / 357-Q / 362-Q / 367-Q / 372-Q | 实测仍未入 registry、目录无条目 |
| **377-Q** | **仍未入册**（registry 0 命中、目录 jsonl 无 M-MP-000172） |

- 目录侧：`通讯与移动大类_目录_v3.jsonl` 306 行内 8 条 BlackBerry（5810/6230/8700/7230/7100/Pearl 8100/Curve 8300/Bold 9000），**无 850**。

## 三、责任与影响

- **登记** 归 01 线（registry id 登记），**补录** 归 03 线（目录 jsonl 加行 + 反链）；02 线只读复核，无写入权；
- 影响：850 为第四批 allocate 唯一硬前置（377-O）；未补录前无法产包、无法反链，但不影响门禁（现 107/107 与 850 无关）。

## 四、结论

registry 1583 条、850 零命中，状态与 372-Q 一致；02 线继续登记，不代改。

## 五、红线自查

未改 registry.jsonl、未改目录 jsonl；零联网零下载；只改 02 目录。
