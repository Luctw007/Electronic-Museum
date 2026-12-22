# 第四批 allocate 规范前置 382O（6 包 done + 4 台 planned + 850）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-382-O（02 线）。定位：登记第四批产包 allocate 规范前置（9-entry 清单：3 包 done + 4 包计划外并行 done + 4 台 planned，另 BlackBerry 850 待补录）。**不产包、不 allocate、不改 registry。**

## 一、清单状态（实测滚动）

| # | 设备 | 目录 id | 状态 |
|---|---|---|---|
| 1 | Amstrad CPC 464 | C-PC-000059 | done（validate 66/66 PASS） |
| 2 | Atari 800 | C-PC-000027 | done |
| 3 | Nokia 5110 | M-MP-0001xx（在册） | done（84/84 PASS） |
| 4 | Atari 400 | C-PC-0000xx | done（计划外并行） |
| 5 | Atari 800XL | C-PC-0000xx | done（计划外并行） |
| 6 | Data General Nova | C-MC-000027 | done（计划外并行） |
| 7 | Osborne 1 | C-PC-0000xx | **done（本轮新增，计划外并行，TASK-378-B，84/84 PASS）** |
| 8~11 | 其余 4 台 + BlackBerry 850 | 4 台真号在册；850 无条目 | planned |

- 进度汇总：**7 包 done（其中 4 包计划外并行）/ 4 台 planned / 850 待补录**；内容包总数由 98 增至 99（osborne-1 为唯一增量），门禁 108/108。

## 二、allocate 前置三条件

1. **目录 id 真号在册**：9 台中 8 台已真号（id_registry 台账 1583 条），**仅 BlackBerry 850（M-MP-000172）目录条目缺失**（382-Q：registry 0 命中、M-MP-000172 精确 0 命中），无法 allocate；
2. **反链可填**：产包前须有目录行可回填 `related_packages`，850 缺行即无法反链（catalog_ref REF-02 会记缺口）；
3. **许可三件套可写**：每包 THIRD_PARTY 需登记资产来源与许可分档，候选模拟器未确证前标「需核实」（382-D 对 osborne-1 已核）。

## 三、本轮结论

- 第四批实际进度：**7 包 done / 4 台 planned / 850 待补录**，与 377-O 相比新增 osborne-1 收口；
- osborne-1 的入闸路径是"03 线直接产包 + 反链同步填全"，未经 02 allocate，说明第四批的并行产包已能绕开 allocate 工序独立闭环（对真号在册设备而言）；
- 02 侧不 allocate、不建 id：850 的 M-MP-000172 已由 343-B 裁决案 A 定案，但**登记在 01 线、补录在 03 线**，02 只等结果；
- 定案前置：850 补录闭环为唯一硬前置，其余 4 台随时可排产。

## 四、遗留

- 850 跨轮第 8 次复核仍未入册（343-B 定案后 352/357/362/367/372/377/382-Q）；
- 4 台 planned 缺模拟器口径确认（多为 none 或候选需核实），allocate 时须逐台复判 media_class 与 bios 口径；
- **轮内增量**：Motorola StarTAC（本清单第 50 号候选）对应的 `motorola-startac` 包已由 03 线 TASK-383-C 在轮内产出（era=1996、spec 0.2、emulator=none、validate 91/91），实际进度应为 **8 done / 3 planned / 850 待补录**；本表按基线时点登记 7 done，不平移为预测值。
- 若 850 与剩余 3 台同时推进，第四批可在下一轮一次收口。

## 五、红线自查

未 allocate、未改 registry、未产包；未改 03 线目录 jsonl；零联网零下载；只改 02 目录。
