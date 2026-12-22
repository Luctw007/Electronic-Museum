# registry 缺条目复核 387Q（BlackBerry 850 · 1583 条零命中）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-387-Q（02 线）。定位：复核 registry 缺条目状态，重点核对 BlackBerry 850（M-MP-000172）是否已入 registry。**只读统计，不改 registry / jsonl；不跑 verify_all。**

## 一、registry 计数实测

```
$ wc -l 02/repo/docs/catalog/registry.jsonl
1583
$ grep -ci blackberry 02/repo/docs/catalog/registry.jsonl
0
$ grep -c M-MP-000172 02/repo/docs/catalog/registry.jsonl
0
```

- `02/repo/docs/catalog/registry.jsonl` 共 **1583 条**，与目录使用 1583、未使用 0 三者相等（387-H 佐证，基线时点 REF 全 0）；
- 关键字 `blackberry` 命中 **0 条**、`M-MP-000172` 精确命中 **0 条**：BlackBerry 850 仍未入册；
- 计数佐证：大类分布 A148 / C505 / E0 / G421 / M306 / P203 / X0 = 1583，与 382 轮逐项一致（零增长）；
- 本续跑时点 03 线 388-C 并行产包 `ti99-4a` 使内容包 100→101，但其目录行 `C-PC-000063` 已在 C 类 505 条内（status=planned、device_id=null），**不新增目录 id**，故 registry 1583 不受影响；`ti99` 在 registry 关键字检索 0 命中（该行以中文名 TI-99/4A 登记）。此 101 为时点读数，不推算门禁新数。

## 二、850 状态链（跨轮滚动）

| 轮次 | 结论 |
|---|---|
| 343-B | 裁决案 A：定案入册，device_id=blackberry-850、目录 id=M-MP-000172 |
| 352-Q / 357-Q / 362-Q / 367-Q / 372-Q / 377-Q / 382-Q | 实测仍未入 registry、目录无条目 |
| **387-Q** | **仍未入册**（registry 0 命中、M-MP-000172 0 命中，第 9 次挂账） |

- 目录侧：`通讯与移动大类_目录_v3.jsonl` 306 行内 8 条 BlackBerry（5810 / 6230 / 8700 / 7230 / 7100 / Pearl 8100 / Curve 8300 / Bold 9000），**无 850**（387-E 同行统计佐证）；
- 注：registry 中确实存在 `C-PC-000172` 与 `G-AC-000172` 两个同序号条目，但均为其它大类设备，**不是** 850 的 M 类 id，不构成「已入册」证据。

## 三、责任与影响

- **登记** 归 01 线（registry id 登记），**补录** 归 03 线（目录 jsonl 加行 + 反链）；02 线只读复核，无写入权；
- 影响面收敛：850 为第四批 allocate 唯一硬前置（387-O），未补录前无法产包、无法反链；不影响门禁（109/109 通过 rc=0，统筹实测、本轮唯一次，与 850 无关）；
- 定性：这是**流程阻塞**而非技术缺陷——id 已定案、内容侧预案已备（BlackBerry850 补录预案系列），缺的是一次跨线登记动作。

## 四、结论与下轮复测项

registry 1583 条、850 零命中，状态与 382-Q 一致；02 线继续登记，不代改。下轮复测项：①850 登记 + 补录是否联办闭环；②388-C 反链回填后 registry 是否仍 1583；③包数时点读数与六处同轮版本号文件的计数行是否同步。建议统筹在下一轮把 850 列为跨线联办项，避免单项永久挂账。

## 五、红线自查

未改 registry.jsonl、未改目录 jsonl；未跑 `verify_all`；零联网零下载；只改 02 目录；未做 git 操作。
