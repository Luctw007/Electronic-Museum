# 第三批四台 manifest 预审 377P（v7 滚动）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-377-P（02 线）。定位：滚动 372-P，预审第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）manifest 预留方案，登记仍待点头。**预审不建正式 manifest、不改 01 线文件、不下载二进制。**

## 一、四台逐字段预审（v7）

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

## 二、滚动更新（vs 372-P）

1. **无回退**：四台仍全部预留方案态、未建 manifest；01 线 `slots/emulators/` 实盘仍 7 个；
2. **registry 覆盖**：四台模拟器均在 34 条 registry 内（377-Q 交叉核对）；
3. **media_class [需核实] 维持**：四台均为有介质模拟器，不适用 media:none 断言；
4. **新增登记**：02 checker 的 device_class 枚举缺 `minicomputer`（377-N），提示四台转正时若用非标准枚举会触发 SV-02；建议四台统一用 `computer`；
5. 02 权威 checker `slot_consistency_check`：完工包 98 / 声明 slot 0 / SC-01 违规 0。

## 三、结论

四台预审字段齐备、可随时转正为 manifest；**唯一前置仍是用户点头**（第三批定案 3 项），02 侧不预置、不代签。

## 四、红线自查

未建 manifest、未改 01 线 slots、未下载模拟器；零联网零下载；只改 02 目录。
