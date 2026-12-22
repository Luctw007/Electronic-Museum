# 第三批四台 manifest 预审 387P（v9 滚动）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-387-P（02 线）。定位：滚动 382-P v8，预审第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）manifest 预留方案，登记仍待点头。**预审不建正式 manifest、不改 01 线文件、不下载二进制；不跑 verify_all。**

## 一、四台逐字段预审（v9）

| 字段 | hercules-s370 | openmsx-msx2 | mini-vmac-macplus | 86box-pcxt |
|---|---|---|---|---|
| 目标设备 | IBM System/370 | MSX2（FS-A1） | Macintosh Plus | IBM PC XT |
| device_class | computer | computer（建议修正：原 console） | computer | computer |
| backend_type | dedicated（预留） | dedicated（预留） | dedicated（预留） | dedicated（预留） |
| module | null（reserved） | null（reserved） | null（reserved） | null（reserved） |
| binary_env | HERCULES_BIN | OPENMSX_BIN | MINIVMAC_BIN | EIGHTYSIXBOX_BIN |
| binary_hint | third_party/hercules | third_party/openmsx | third_party/minivmac | third_party/86box |
| media_class | tape[需核实] | cartridge[需核实] | disk[需核实] | disk[需核实] |
| 许可 | QPL 已核实；S/370 支持需核实 | GPLv2 已核实 | GPL 需核实 | GPLv2 已核实 |

## 二、滚动更新（vs 382-P v8）

1. **无回退**：四台仍全部预留方案态、未建 manifest；01 线 `slots/emulators/` 实盘仍 7 个（387-M 实测）；
2. **registry 覆盖**：四台模拟器在母表 34 条内均在册（Hercules / openMSX / Mini vMac / 86Box 均命中），无缺条目；
3. **media_class [需核实] 维持**：四台均为有介质模拟器，不适用 media:none 断言，转正前须补实 media_class 依据；
4. **枚举差提示延续**：02 checker 的 device_class 枚举缺 `minicomputer`（387-N 第三次复起，既有假阳性），四台转正时若用非标准枚举会触发 SV-02；**建议四台统一用 `computer`**；
5. **新增参照**：motorola-startac 以 `emulator=none` 落地、validate 91/91 PASS，可作「无介质静态演示」模板；osborne-1 以 `computer` 类落地、84/84 PASS，可作「八字段 + runtime none」转正模板；
6. **388-C 参照**：本窗口 03 线试产 `ti99-4a`（validate 78/78 PASS），说明第四批试产链已可跑通，但第三批四台的点头前置与之无关，不互相推进。

## 三、结论

四台预审字段齐备、可随时转正为 manifest；**唯一前置仍是用户点头**（第三批定案 3 项：顺序确认 / 模拟器合规路径 / BIOS-ROM 红线），02 侧不预置、不代签、不下载二进制。门禁基线 109/109 通过 rc=0（统筹实测、本轮唯一次）与本卡无冲突。

## 四、遗留与下轮复测项

- 四台均无二进制来源确认（binary_hint 只写目录名，实体由用户自备），转正后 SV-03 会按「无 binary」通过，但「真跑」仍依赖用户装置；
- openmsx-msx2 的 device_class 历史值 `console` 仍待修正为 `computer`，修正动作在 01 线建 manifest 时完成；
- 下轮复测项：用户点头是否到位、01 线槽位是否由 7 增至 11、四台转正时 media_class 依据是否补齐。

## 五、红线自查

未建 manifest、未改 01 线 slots、未下载模拟器二进制；未跑 `verify_all`；零联网零下载；只改 02 目录；未做 git 操作。
