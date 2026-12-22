# 第四批 allocate 规范前置 392O（392-O · 管线线）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-392-O（02 管线线）。轮：392 轮。日期：2026-12-10。上游母本：`第四批allocate前置_387O.md`（3821 字节）。
> 定位：滚动 387O，登记第四批产包 allocate 规范前置（9-entry 清单：清单内 3 + 计划外并行 6，另 3 台 planned，BlackBerry 850 待补录）。**不产包、不 allocate、不改 registry；不跑 verify_all。**

## 一、清单状态（本轮实读滚动）

| # | 设备 | 目录 id | 状态（核实依据） |
|---|---|---|---|
| 1 | Amstrad CPC 464 | C-PC-000059 | done（validate 66/66 PASS，本轮抽验） |
| 2 | Atari 800 | C-PC-000027 | done |
| 3 | Nokia 5110 | M-MP-0001xx（在册） | done（validate 84/84 PASS，本轮抽验） |
| 4 | Atari 400 | C-PC-0000xx | done（计划外并行） |
| 5 | Atari 800XL | C-PC-0000xx | done（计划外并行） |
| 6 | Data General Nova | C-MC-000027 | done（计划外并行） |
| 7 | Osborne 1 | C-PC-0000xx | done（计划外并行，TASK-378-B，84/84 PASS） |
| 8 | Motorola StarTAC | M-MP-000xxx | done（387 增量，TASK-383-C，91/91 PASS） |
| 9 | TI-99/4A | **C-PC-000063** | **done（TASK-388-C，validate 78/78；目录行本轮已转 status=done、device_id=ti99-4a、反链回填后 REF-02 0）** |
| 10~12 | Manchester Mark 1 / IBM 701 / Palm III | 真号在册 | **planned（3 台）** |
| 13 | BlackBerry 850 | **M-MP-000172（无条目）** | **待补录** |

- 进度实读：**9 包 done（清单内 3 + 计划外并行 6）/ 3 台 planned / 850 待补录**；
- 与 387 的「8 done / 4 planned」相比：`ti99-4a` 由 387 时点读数转为本轮**确认收口**（目录行 done + 反链回填 + `catalog_ref` FAIL 0），故 planned 由 4 降为 3；
- 内容包实读 101（03 线 41 + 05 线 60），门禁 110/110 通过 rc=0（统筹实测、本轮唯一一次）。

## 二、allocate 前置三条件（逐项复核）

| # | 条件 | 本轮实读 | 判定 |
|---|---|---|---|
| 1 | 目录 id 真号在册 | `id_registry --report` 台账 1583 条（A148 / C505 / E0 / G421 / M306 / P203 / X0）；**仅 BlackBerry 850（M-MP-000172）缺条目** | 12 台可 allocate，850 不可 |
| 2 | 反链可填 | 产包前须有目录行可回填 `related_packages`；850 缺行即无法反链；`ti99-4a` 的 `C-PC-000063` 已 done，反链闭环 | 850 阻塞，其余通 |
| 3 | 许可三件套可写 | 每包 THIRD_PARTY 需登记资产来源与许可分档；3 台 planned 的候选模拟器口径未确证者标「需核实」（392-D 已核 ti99-4a） | 逐台复判后可写 |

## 三、planned 三台前置评估

| 设备 | 目录 id 状态 | 模拟器口径 | allocate 阻力 |
|---|---|---|---|
| Manchester Mark 1 | 真号在册 | 教学模拟器 / PSharp Baby「需核实」 | 低（可走 emulator=none 静态演示） |
| IBM 701 | 真号在册 | 无成熟模拟器，none | 低 |
| Palm III | 真号在册 | CloudpilotEmu（GPL-3.0，母表 bone） | 中（media_class firmware / app_package 需定） |

> 口径提示：走「`emulator=none` + 原创低模」路径可绕开模拟器合法性争议（`motorola-startac`、`ti99-4a` 已示范），这是三台 planned 的最低阻力排产方式。

## 四、结论

- 第四批进度：**9 done / 3 planned / 850 待补录**；与 382 的 7 done 相比新增 motorola-startac 与 ti99-4a 两台收口；
- 「03 线直接产包 + 反链同步填全」的入闸路径已成常态，对真号在册设备可绕开 02 allocate 独立闭环（`ti99-4a` 本轮即为该路径的成功样本）；
- 02 侧不 allocate、不建 id：850 的 M-MP-000172 已由 343-B 裁决案 A 定案，但**登记在 01 线、补录在 03 线**，02 只等结果；
- 定案前置：850 补录闭环为唯一硬前置，其余 planned 随时可排产（须逐台复判 media_class 与 bios 口径）。

## 五、红线自查

未 allocate、未改 registry、未产包；未改 03 线目录 jsonl；未跑 `verify_all`；零联网零下载；只改 02 目录；未做 git 操作。

## 六、遗留与下轮复测项

- 850 跨轮第 10 次复核仍未入册（343-B 定案后 352/357/362/367/372/377/382/387/392-Q）；
- 3 台 planned 缺模拟器口径确认（多为 none 或候选需核实），allocate 时须逐台复判；
- 部分目录 id 写作 `0xx` 占位（母本沿袭），精确 id 需 03 线目录行实读补全，标「需核实」；
- 下轮复测项：①3 台 planned 是否转 done；②850 是否补录；③内容包是否由 101 继续增长；④门禁新数由统筹复测。
