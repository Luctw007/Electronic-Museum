# registry 缺条目复核卡 352Q（34 条完整复核）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-352-Q（02 线）。定位：在 347-I 补录 registry 30→34 后，复核是否仍存缺条目。**只读复核，不改 registry 两份文件。**

---

## 一、34 条现状核对（实测）

`emulators_registry.json` = **34 条**，347-I 补录的 4 条均在册：

| 补录条目 | 许可 | 后端 | 槽位关联 | 在册 |
|---|---|---|---|---|
| openmsx | GPL-2.0 已核实 | dedicated | openmsx-msx2（预留） | ✓ |
| simh-hp2100 | SIMH 自定许可（需核实） | simh | 已转正（196-A） | ✓ |
| simh-nova | SIMH 自定许可（需核实） | simh | 已转正（201-A） | ✓ |
| simh-altair-8800 | SIMH 自定许可（需核实） | simh | 已转正（201-B） | ✓ |

## 二、缺条目复查

对照模拟器清单（其它信息 30 条目）+ 槽位实盘 7 manifest，排查「有槽位/有清单但 registry 未登记」条目：
- 7 个 manifest（fake-slot/mame-apple2/simh-altair-8800/simh-hp2100/simh-nova/simh-pdp8/stella）→ 均已在 registry；
- 第三批四台（hercules-s370/openmsx-msx2/mini-vmac-macplus/86box-pcxt）→ hercules/86box/mini-vmac/openmsx 均在 registry；
- **结论：无新增缺口**。

## 三、与 352-M 三方对照衔接

registry 34 条 ↔ 模拟器清单 ↔ 槽位状态一致（见 模拟器清单同步_352M.md）。

## 四、结论

registry **无缺条目，34 条完整**。

## 五、红线自查

未改 emulators_registry.md/json、未改 01 线文件、未注册槽位、未建 manifest、未改 catalog registry.jsonl；许可按 342-D「已核实」登记、未臆造未核实许可；只改 02 目录。
