# 第三批四台 manifest 预审 392P（392-P · 管线线）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-392-P（02 管线线）。轮：392 轮。日期：2026-12-10。上游母本：`第三批四台manifest预审_387P.md`（v9，3488 字节）。
> 定位：滚动 387-P v9，预审第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）manifest 预留方案，登记仍待用户点头。**预审不建正式 manifest、不改 01 线文件、不下载二进制；不跑 verify_all。**

## 一、四台逐字段预审（v10）

| 字段 | hercules-s370 | openmsx-msx2 | mini-vmac-macplus | 86box-pcxt |
|---|---|---|---|---|
| 目标设备 | IBM System/370 | MSX2（FS-A1） | Macintosh Plus | IBM PC XT |
| device_class | computer | computer（建议修正：历史值 console） | computer | computer |
| backend_type | dedicated（预留） | dedicated（预留） | dedicated（预留） | dedicated（预留） |
| module | null（reserved） | null（reserved） | null（reserved） | null（reserved） |
| binary_env | HERCULES_BIN | OPENMSX_BIN | MINIVMAC_BIN | EIGHTYSIXBOX_BIN |
| binary_hint | third_party/hercules | third_party/openmsx | third_party/minivmac | third_party/86box |
| media_class | tape[需核实] | cartridge[需核实] | disk[需核实] | disk[需核实] |
| 许可 | QPL 已核实；S/370 支持需核实 | GPLv2 已核实 | GPL 需核实 | GPLv2 已核实 |

> 字段齐备度：四台 8 个字段全部有值（含 `null` 预留语义），无空缺；唯 `media_class` 四台均为「[需核实]」态。

## 二、滚动更新（vs 387-P v9）

| # | 变化项 | 结论 |
|---|---|---|
| 1 | 无回退 | 四台仍全部预留方案态、未建 manifest；01 线 `slots/emulators/` 实盘仍 7 个（392-M 实读） |
| 2 | registry 覆盖 | 四台模拟器在母表 34 条内均在册（Hercules / openMSX / Mini vMac / 86Box-PCem 均命中），无缺条目 |
| 3 | media_class | 四台「[需核实]」维持；均为有介质模拟器，不适用 media:none 断言，转正前须补实依据 |
| 4 | 枚举差提示 | 02 checker 缺 `minicomputer`（392-N 第四次复起），四台转正若用非标准枚举会触发 SV-02；**建议统一用 `computer`** |
| 5 | 新增参照 | `ti99-4a`（5 原创低模 / 111 顶点 / 138 三角面 / 78 断言 PASS）成为第三例原创低模样板，与 motorola-startac、osborne-1 并列 |
| 6 | 与第四批无耦合 | 第四批 ti99-4a 已收口，但**不推进第三批点头**，两批前置互不替代 |

## 三、转正前检查清单（四台通用）

| # | 检查项 | 状态 |
|---|---|---|
| 1 | slot_id 唯一、命名合法 | 待建 manifest 时验证 |
| 2 | device_class 取 `computer`（避开枚举差） | 建议采纳 |
| 3 | backend_type = dedicated | 已预填 |
| 4 | binary_hint 指向用户自备目录，不含实体 | 已预填 |
| 5 | media_class 有可靠依据（不得沿用[需核实]） | **未完成** |
| 6 | 许可简写 + licenses/ 注记齐 | 部分需核实（Mini vMac / openMSX） |
| 7 | 03 侧有可用内容包（反链前置） | 待确认，标「需核实」 |

## 四、结论

四台预审字段齐备、可随时转正为 manifest；**唯一前置仍是用户点头**（第三批定案 3 项：顺序确认 / 模拟器合规路径 / BIOS-ROM 红线），02 侧不预置、不代签、不下载二进制。门禁 110/110 通过 rc=0（统筹实测、本轮唯一一次）与本卡无冲突。

## 五、红线自查

未建 manifest、未改 01 线 slots、未下载模拟器二进制；未跑 `verify_all`；零联网零下载；只改 02 目录；未做 git 操作。

## 六、遗留与下轮复测项

- 四台均无二进制来源确认（binary_hint 只写目录名，实体由用户自备），转正后 SV-03 会按「无 binary」通过，但「真跑」仍依赖用户装置；
- openmsx-msx2 的 device_class 历史值 `console` 仍待修正为 `computer`，修正动作在 01 线建 manifest 时完成；
- 四台媒体类目依据均缺（tape / cartridge / disk 各 2），是转正最大实质缺口；
- 下轮复测项：①用户点头是否到位；②01 线槽位是否由 7 增至 11；③media_class 依据是否补齐；④是否出现第五台候选。
