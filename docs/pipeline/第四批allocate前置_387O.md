# 第四批 allocate 规范前置 387O（8 done / 4 planned / 850 待补录）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-387-O（02 线）。定位：登记第四批产包 allocate 规范前置（9-entry 清单：清单内 3 + 计划外并行 done + 4 台 planned，另 BlackBerry 850 待补录）。**不产包、不 allocate、不改 registry；不跑 verify_all。**

## 一、清单状态（基线时点实测滚动）

| # | 设备 | 目录 id | 状态 |
|---|---|---|---|
| 1 | Amstrad CPC 464 | C-PC-000059 | done（validate 66/66 PASS） |
| 2 | Atari 800 | C-PC-000027 | done |
| 3 | Nokia 5110 | M-MP-0001xx（在册） | done（84/84 PASS） |
| 4 | Atari 400 | C-PC-0000xx | done（计划外并行） |
| 5 | Atari 800XL | C-PC-0000xx | done（计划外并行） |
| 6 | Data General Nova | C-MC-000027 | done（计划外并行） |
| 7 | Osborne 1 | C-PC-0000xx | done（计划外并行，TASK-378-B，84/84 PASS） |
| 8 | Motorola StarTAC | M-MP-000xxx | **done（387 轮增量，TASK-383-C，91/91 PASS）** |
| 9~12 | 其余 4 台 + BlackBerry 850 | 4 台真号在册；850 无条目 | planned |

- 进度汇总（基线）：**8 包 done（其中 5 包计划外并行）/ 4 台 planned / 850 待补录**；内容包基线 100、门禁 109/109 通过 rc=0（统筹实测、本轮唯一次）。
- **时点读数（不推算）**：03 线 388-C 续卡于本窗口试产下一台 `ti99-4a`（候选表第 ti-994a 位），本卡执行时点读数变为 9 done / 3 planned；388-C 卡自述「本轮产包仅此 1 台」并含「回填 catalog 目录 done 标记」，其目录反链尚未回填（387-H：REF-02 1）。该 9 done 为时点读数，不平移为预测值、不推算门禁新数，列下轮复测项。

## 二、allocate 前置三条件

1. **目录 id 真号在册**：id_registry 台账 1583 条（148+505+0+421+306+203+0），**仅 BlackBerry 850（M-MP-000172）目录条目缺失**（387-Q：registry 0 命中、精确 0 命中），无法 allocate；
2. **反链可填**：产包前须有目录行可回填 `related_packages`，850 缺行即无法反链（catalog_ref REF-02 会记缺口）；388-C 的 ti99-4a 目录行 `C-PC-000063` 仍 status=planned、device_id=null，同样待回填；
3. **许可三件套可写**：每包 THIRD_PARTY 需登记资产来源与许可分档，候选模拟器未确证前标「需核实」（387-D 对 motorola-startac 已核）。

## 三、本轮结论

- 第四批基线进度：**8 包 done / 4 台 planned / 850 待补录**；与 382-O 的 7 done 相比新增 motorola-startac 收口；
- 「03 线直接产包 + 反链同步填全」的入闸路径已成常态（osborne-1 / motorola-startac），对真号在册设备可绕开 02 allocate 独立闭环；
- 02 侧不 allocate、不建 id：850 的 M-MP-000172 已由 343-B 裁决案 A 定案，但**登记在 01 线、补录在 03 线**，02 只等结果；
- 定案前置：850 补录闭环为唯一硬前置，其余 planned 随时可排产（须逐台复判 media_class 与 bios 口径）。

## 四、遗留与下轮复测项

- 850 跨轮第 9 次复核仍未入册（343-B 定案后 352/357/362/367/372/377/382/387-Q）；
- 4 台 planned 缺模拟器口径确认（多为 none 或候选需核实），allocate 时须逐台复判；
- 下轮复测项：①388-C 的 ti99-4a 目录 done 标记与反链是否回填、9 done 是否稳定；②388-G 占位盒转产（system360）是否影响第四批候选表；③内容包数 101 时点读数是否稳定，门禁新数由统筹复测。

## 五、红线自查

未 allocate、未改 registry、未产包；未改 03 线目录 jsonl；未跑 `verify_all`；零联网零下载；只改 02 目录；未做 git 操作。
