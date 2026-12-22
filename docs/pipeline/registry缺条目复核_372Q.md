# registry 缺条目复核卡 372Q（34 条 + 850 仍未入册）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-372-Q（02 线）。定位：滚动 367-Q，复核 registry 缺条目与 BlackBerry 850 入册状态。**只读复核，不改 registry 两份文件。**

---

## 一、计数现状（实测）

| 项 | 实测 |
|---|---|
| 目录 id 台账 `docs/catalog/registry.jsonl` | **1583 条** |
| 模拟器 registry `docs/emulators_registry.json` | **34 条** |
| 目录条目（03+05 jsonl） | 1583 行 |
| M-MP-000172（BlackBerry 850） | **0 命中**（registry.jsonl 与目录均无） |

## 二、模拟器 registry 缺条目复查

- 7 个 manifest（fake-slot/mame-apple2/simh-altair-8800/simh-hp2100/simh-nova/simh-pdp8/stella）→ 均已在 registry；
- 第三批四台（hercules-s370/openmsx-msx2/mini-vmac-macplus/86box-pcxt）→ 均在 registry；
- 03 线并行 atari-400 / atari-800xl：runtime.emulator=**none** → 无模拟器登记义务；
- 03 线并行 data-general-nova：runtime.emulator=**simh-nova** → **复用既有 simh-nova 条目**，不新增 registry 计数；
- 第四批 9 台 emulator 全 none → 无模拟器登记义务；
- **结论：模拟器 registry 无缺条目，34 条完整（与 362/367-Q 一致，无新增无回退）。**

## 三、BlackBerry 850 状态（本卡重点）

- `registry.jsonl` 1583 条**无 M-MP-000172**；03/05 目录 jsonl 亦无该条目（精确检索 0 命中）；
- 343-B 裁决案 A 的「定案入册」尚未被 01 线登记、03 线补录执行；
- 结论：**850 仍未入册**，属目录 id 补录缺口（非模拟器 registry 缺口）。

## 四、结论

模拟器 registry 34 条完整、无新增缺口；目录侧唯一未闭环为 BlackBerry 850 补录。

## 五、红线自查

未改 registry.jsonl、未改 emulators_registry.md/json、未改 01 线文件、未注册槽位、未建 manifest；许可未臆造；只改 02 目录。
