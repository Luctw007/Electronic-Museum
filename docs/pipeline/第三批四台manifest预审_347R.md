# 第三批四台 manifest 预审卡 v2（347R）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-347-R（02 线）。定位：接 342-J 滚动，在 347-E media:none 语义定稿、347-K 槽位契约 v0.5 定稿后，滚动第三批四台 manifest 字段预审清单。**预审不建正式 manifest、不改 01 线文件、不下载任何模拟器二进制。**

---

## 一、四台逐字段预审表（滚动 v2）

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
| 入口与参数 | 预留（module=null，转正时经 manifest module 声明后端骨架；机型参数 [需核实]） | 预留（同上；FS-A1 参数 [需核实]） | 预留（同上；ROM 路径需核实） | 预留（同上；BIOS ROM 路径需核实） |
| 许可三件套 | QPL 已核实；S/370 支持需核实 | GPLv2 已核实 | GPL 需核实（精确版本未定） | GPLv2 已核实 |

## 二、滚动更新（vs 342-J）

1. **media_class [需核实] 项复核**：四台均为**有介质模拟器**（tape/cartridge/disk），**不适用 media:none 断言**（347-E R-092），故 media_class 维持 [需核实]、待转正时按 347-E/347-F media:none 语义与 ROM 红线口径关闭。
2. **openmsx registry 缺口已勾销**：347-I 已补录 openmsx 条目（GPL-2.0 已核实、reserved 预留），342-J 登记的「registry 缺 openmsx」已闭环。
3. 槽位契约引用更新为 **v0.5 定稿**（347-K，含「预留方案态」四态契约）。

## 三、与两份母本对照

四台 backend_type=dedicated（预留）、binary_env/binary_hint、许可隔离（二进制不进仓）逐项与 01 线 slots README「第三批真跑候选槽位预留」+ 第三批真跑候选槽位预留_v1.md 一致；hercules-s370 media_class「tape」vs README「tape,disk」差 1 项据实登记（转正时以 347-E/347-F 口径关闭）。

## 四、槽位实盘现状

01 线 `slots/emulators/` 现 7 个 manifest（fake-slot/mame-apple2/simh-altair-8800/simh-hp2100/simh-nova/simh-pdp8/stella）；第三批四台均未建 manifest（预留方案态）。

## 五、验收证据

```
① slot_check.py --help → usage: slot_check.py [-h] [--json] slots_root（SV-01~05）
② slot_check.py D:\work\01\repo\01\slots → 全 PASS、RC=0（校验 7 个既有 manifest 样例，未改 01 线文件）
③ 预审表四台字段与两份母本逐项对照（贴对照，hercules-s370 media_class 差 1 项据实登记）
```

## 六、红线自查

不建正式 manifest、不改 01 线文件、不注册槽位、不下载任何模拟器二进制；media_class 全部标 [需核实]；只改 02 目录。
