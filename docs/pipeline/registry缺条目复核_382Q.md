# registry 缺条目复核 382Q（BlackBerry 850）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-382-Q（02 线）。定位：复核 registry 缺条目状态，重点核对 BlackBerry 850（M-MP-000172）是否已入 registry。**只读统计，不改 registry / jsonl。**

## 一、registry 计数实测

```
registry lines 1583   blackberry 0   M-MP-000172 0
```

- `02/repo/docs/catalog/registry.jsonl` 共 **1583 条**，与目录使用 1583、未使用 0 三者相等（382-H 佐证）；
- 关键字 `blackberry` 命中 **0 条**、`M-MP-000172` 精确命中 **0 条**：BlackBerry 850 仍未入册；
- 计数佐证：大类分布 A148 / C505 / E0 / G421 / M306 / P203 / X0 = 1583，与 377 轮逐项一致（零增长 —— 本轮新增内容包 osborne-1 未新增目录 id）。

## 二、850 状态链（跨轮滚动）

| 轮次 | 结论 |
|---|---|
| 343-B | 裁决案 A：定案入册，device_id=blackberry-850、目录 id=M-MP-000172 |
| 352-Q / 357-Q / 362-Q / 367-Q / 372-Q / 377-Q | 实测仍未入 registry、目录无条目 |
| **382-Q** | **仍未入册**（registry 0 命中、M-MP-000172 0 命中） |

- 目录侧：`通讯与移动大类_目录_v3.jsonl` 306 行内 8 条 BlackBerry（5810 / 6230 / 8700 / 7230 / 7100 / Pearl 8100 / Curve 8300 / Bold 9000），**无 850**（382-E 同行统计佐证）；
- 注：registry 中确实存在 `C-PC-000172` 与 `G-AC-000172` 两个同序号条目，但均为其它大类设备，**不是** 850 的 M 类 id，不构成"已入册"证据。

## 三、责任与影响

- **登记** 归 01 线（registry id 登记），**补录** 归 03 线（目录 jsonl 加行 + 反链）；02 线只读复核，无写入权；
- 影响面收敛：850 为第四批 allocate 唯一硬前置（382-O），未补录前无法产包、无法反链；不影响门禁（108/108 与 850 无关）；
- 定性：这是**流程阻塞**而非技术缺陷——id 已定案、内容侧预案已备（BlackBerry850 补录预案系列），缺的是一次跨线登记动作。

## 四、结论

registry 1583 条、850 零命中，状态与 377-Q 一致；02 线继续登记，不代改。建议统筹在下一轮把 850 登记 + 补录列为跨线联办项，避免单项永久挂账。

## 五、红线自查

未改 registry.jsonl、未改目录 jsonl；零联网零下载；只改 02 目录。
