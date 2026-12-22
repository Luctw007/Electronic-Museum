# 第四批 allocate 规范前置 377O

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-377-O（02 线）。定位：登记第四批产包 allocate 规范前置（9-entry 清单：3 包 done / 6 台 planned，另 BlackBerry 850 待补录）。**不产包、不 allocate、不改 registry。**

## 一、9-entry 清单状态（实测滚动）

| # | 设备 | 目录 id | 状态 |
|---|---|---|---|
| 1 | Amstrad CPC 464 | C-PC-000059 | done（66/66 PASS） |
| 2 | Atari 800 | C-PC-000027 | done |
| 3 | Nokia 5110 | M-MP-0001xx（在册） | done（84/84 PASS） |
| 4 | Atari 400 | C-PC-0000xx | done（计划外并行） |
| 5 | Atari 800XL | C-PC-0000xx | done（计划外并行） |
| 6 | Data General Nova | C-MC-000027 | done（计划外并行） |
| 7~10 | 其余 4 台 + BlackBerry 850 | 9 台真号在册（850 除外） | planned |

## 二、allocate 前置三条件

1. **目录 id 真号在册**：9 台中 8 台已真号（id_registry 台账 1583 条），**仅 BlackBerry 850（M-MP-000172）目录条目缺失**，无法 allocate；
2. **反链可填**：产包前须有目录行可回填 `related_packages`，850 缺行即无法反链（catalog_ref REF-02 会记缺口）；
3. **许可三件套可写**：每包 THIRD_PARTY 需登记资产来源与许可分档，候选模拟器未确证前标「需核实」。

## 三、本轮结论

- 第四批实际进度：**6 包 done（含 3 包计划外并行）/ 4 台 planned / 850 待补录**，与 372-O 相比新增 data-general-nova 与 atari 两包收口；
- 02 侧不 allocate、不建 id：850 的 M-MP-000172 已由 343-B 裁决案 A 定案，但**登记动作在 01 线、补录在 03 线**，02 只等结果；
- 定案前置：850 补录闭环为唯一硬前置，其余 4 台随时可排产。

## 四、红线自查

未 allocate、未改 registry、未产包；未改 03 线目录 jsonl；零联网零下载；只改 02 目录。
