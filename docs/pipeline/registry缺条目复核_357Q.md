# registry 缺条目复核卡 357Q（34 条完整 + 850 待补录）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-357-Q（02 线）。定位：滚动 352-Q，复核模拟器 registry 与目录 id 是否仍存缺条目。**只读复核，不改 registry 两份文件。**

---

## 一、34 条现状核对（实测）

`emulators_registry.json` = **34 条**，与 352-Q 一致无变化。347-I 补录 4 条均在册：

| 补录条目 | 许可 | 后端 | 槽位关联 | 在册 |
|---|---|---|---|---|
| openmsx | GPL-2.0 已核实 | dedicated | openmsx-msx2（预留） | ✓ |
| simh-hp2100 | SIMH 自定许可（需核实） | simh | 已转正（196-A） | ✓ |
| simh-nova | SIMH 自定许可（需核实） | simh | 已转正（201-A） | ✓ |
| simh-altair-8800 | SIMH 自定许可（需核实） | simh | 已转正（201-B） | ✓ |

## 二、缺条目复查

- 7 个 manifest（fake-slot/mame-apple2/simh-altair-8800/simh-hp2100/simh-nova/simh-pdp8/stella）→ **均已在 registry**；
- 第三批四台（hercules-s370/openmsx-msx2/mini-vmac-macplus/86box-pcxt）→ hercules/pc86box/86box/mini-vmac/openmsx 均在 registry；
- 第四批 9 台 emulator 全 none，无模拟器登记义务；
- **模拟器 registry 无新增缺口**。

## 三、目录 id 侧（非模拟器 registry）

- 第四批 9 台真号在册（含 amstrad-cpc464 已 done）；
- **BlackBerry 850（M-MP-000172）实测仍未入 `id_registry`、目录 jsonl 无该条目**——属 01 线登记 + 03 线补录，
  不属模拟器 registry 缺口，滚动登记待补。

## 四、结论

模拟器 registry **34 条完整、无缺条目**；目录侧唯一未闭环为 BlackBerry 850 补录。

## 五、红线自查

未改 emulators_registry.md/json、未改 01 线文件、未注册槽位、未建 manifest、未改 catalog registry.jsonl；许可未臆造；只改 02 目录。
