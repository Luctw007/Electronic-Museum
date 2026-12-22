# 第三批四台 manifest 预审卡 v6（372P）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-372-P（02 线）。定位：滚动 367-P，预审第三批四台（hercules/openmsx/mini-vmac/86box）manifest 预留方案，登记仍待点头。**预审不建正式 manifest、不改 01 线文件、不下载任何模拟器二进制。**

---

## 一、四台逐字段预审表（滚动 v6）

| 字段 | hercules-s370 | openmsx-msx2 | mini-vmac-macplus | 86box-pcxt |
|---|---|---|---|---|
| 目标设备 | IBM System/370 | MSX2（FS-A1） | Macintosh Plus | IBM PC XT |
| slot_id | hercules-s370 | openmsx-msx2 | mini-vmac-macplus | 86box-pcxt |
| device_class | computer | console | computer | computer |
| backend_type | dedicated（预留） | dedicated（预留） | dedicated（预留） | dedicated（预留） |
| module | null（reserved 预留） | null（reserved 预留） | null（reserved 预留） | null（reserved 预留） |
| binary_env | HERCULES_BIN | OPENMSX_BIN | MINIVMAC_BIN | EIGHTYSIXBOX_BIN |
| binary_hint | third_party/hercules | third_party/openmsx | third_party/minivmac | third_party/86box |
| media_class | tape（[需核实]） | cartridge（[需核实]） | disk（[需核实]） | disk（[需核实]） |
| 入口与参数 | 预留（module=null；机型参数 [需核实]） | 预留（FS-A1 参数 [需核实]） | 预留（ROM 路径需核实） | 预留（BIOS ROM 路径需核实） |
| 许可三件套 | QPL 已核实；S/370 支持需核实 | GPLv2 已核实 | GPL 需核实 | GPLv2 已核实 |

## 二、滚动更新（vs 367-P）

1. **无回退**：四台仍全部预留方案态、未建 manifest；01 线 `slots/emulators/` 实盘仍为 7 个 manifest。
2. **registry 覆盖**：hercules / openmsx / 86box(PC-86box) / mini-vmac 均在 34 条 registry 内（372-Q 实测）。
3. **media_class [需核实] 维持**：四台均为有介质模拟器，不适用 media:none 断言，待转正时关闭。
4. **taxonomy 归属**：四台 taxonomy_path 均落在 taxonomy.json 权威树内（1583 条孤路径 0）。
5. 03 线并行 atari-400 / atari-800xl（emulator=none）与 data-general-nova（emulator=simh-nova，复用既有槽位）入闸不改变第三批四台状态。
6. 权威 checker（slot_consistency_check）：完工包 98 / 声明 slot 0 / SC-01 违规 0。

## 三、与两份母本对照

四台 backend_type=dedicated（预留）、binary_env/binary_hint、许可隔离逐项与 01 线 slots README
「第三批真跑候选槽位预留」+ 预留方案卡一致；hercules-s370 media_class「tape」vs README「tape,disk」差 1 项据实登记。

## 四、槽位实盘现状

7 个 manifest（fake-slot/mame-apple2/simh-altair-8800/simh-hp2100/simh-nova/simh-pdp8/stella）；
第三批四台均未建 manifest（预留方案态），**仍待用户点头**。

## 五、验收证据

```
① slot_check.py --help → usage: slot_check.py [-h] [--json] slots_root（SV-01~05）
② 预审表四台字段与两份母本逐项对照（hercules-s370 media_class 差 1 项据实登记）
③ verify_all --daily --cache → 107/107 通过、RC=0
```

## 六、红线自查

不建正式 manifest、不改 01 线文件、不注册槽位、不下载任何模拟器二进制；media_class 全部标 [需核实]；只改 02 目录。
