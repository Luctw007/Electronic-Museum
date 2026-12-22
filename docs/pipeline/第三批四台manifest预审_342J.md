# 第三批四台 manifest 规范预审卡 342J（逐字段预审 + 母本对照）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-342-J（02 线）。定位：为第三批四台槽位起草 manifest.json 字段预审清单，供点头后按第二批 SIMH 先例一步转正。**预审不建正式 manifest、不改 01 线文件、不下载任何模拟器二进制。**

---

## 一、四台逐字段预审表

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
| 入口与参数 | 预留（module=null，转正时经 manifest module 声明后端骨架；机型参数 [需核实]） | 预留（同上；机型 FS-A1 参数 [需核实]） | 预留（同上；ROM 路径需核实） | 预留（同上；BIOS ROM 路径需核实） |
| 许可三件套 | QPL 已核实；S/370 支持需核实 | GPLv2 已核实 | GPL 需核实（精确版本未定） | GPLv2 已核实 |

## 二、与两份母本对照

### 2.1 对照 01 线 slots README「第三批真跑候选槽位预留（TASK-251-B）」

| 台 | 预审（本卡） | README 预留表 | 一致性 |
|---|---|---|---|
| hercules-s370 | tape（[需核实]） | tape, disk（[需核实]） | **media_class 差 1 项**（本卡按 342-J 任务书「tape」；README 记「tape, disk」——据实登记，转正时以 342-E/342-S 评审口径关闭） |
| openmsx-msx2 | cartridge（[需核实]） | cartridge（[需核实]） | 一致 |
| mini-vmac-macplus | disk（[需核实]） | disk（[需核实]） | 一致 |
| 86box-pcxt | disk（[需核实]） | disk（[需核实]） | 一致 |

### 2.2 对照 01 线 第三批真跑候选槽位预留_v1.md（TASK-251-B）

四台 backend_type=dedicated（预留）、binary_env/binary_hint、许可隔离（二进制不进仓）逐项一致；预留口径裁决（backend_type 统一 dedicated、不建 manifest 预留、许可分条款、ALIASES 归一）与本卡一致。

## 三、emulators_registry 缺口登记

`emulators_registry.md` 现无 **openmsx** 条目（hercules / 86box / mini-vmac / pc86box 均在册）——**转正时须补 openmsx registry 条目**（slot_id=openmsx-msx2、backend_type=dedicated、license=GPLv2）。

## 四、槽位实盘现状（实测）

01 线 `slots/emulators/` 现 **7 个 manifest**：fake-slot / mame-apple2 / simh-altair-8800 / simh-hp2100 / simh-nova / simh-pdp8 / stella。**第三批四台均未建 manifest**（预留方案态，符合 342-Q 增补口径）。

## 五、验收证据

```
① slot_check.py --help → usage: slot_check.py [-h] [--json] slots_root（槽位与介质校验器，SV-01~05）
② slot_check.py D:\work\01\repo\01\slots → 全 PASS、RC=0（校验 7 个既有 manifest 样例，未改 01 线任何文件）
③ emulators_registry.md：hercules/86box/mini-vmac/pc86box 在册，openmsx 缺条目（已登记）
④ slots/emulators/ 实盘 7 manifest，第三批四台未建（已登记）
```

## 六、红线自查

不建正式 manifest、不改 01 线文件、不注册槽位、不下载任何模拟器二进制；media_class 全部标 [需核实]（转正时以 342-E/342-S 评审口径关闭）；只改 02 目录。
