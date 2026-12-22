# TASK-342-J 完成报告

## 一、任务
为第三批四台槽位（openmsx-msx2 / mini-vmac-macplus / 86box-pcxt / hercules）起草 manifest.json 字段预审清单（media_class / 入口 / 参数等），供点头后按第二批 SIMH 先例一步转正。预审不建正式 manifest。

## 二、交付物
`D:\work\02\repo\docs\第三批四台manifest预审_342J.md`（新增，预审不建 manifest）：
① 四台逐字段预审表（slot_id / device_class / backend_type / module / binary_env / binary_hint / media_class / 入口与参数 / 许可三件套）；
② 与两份母本对照（slots README + 第三批真跑候选槽位预留_v1.md）——hercules-s370 media_class 记「tape」vs README「tape,disk」差 1 项，据实登记；
③ emulators_registry 缺口——现无 openmsx 条目，转正时须补；
④ 槽位实盘 7 manifest + 第三批四台未建（预留方案态）。

## 三、验收证据
```
① slot_check.py --help → usage: slot_check.py [-h] [--json] slots_root（SV-01~05）
② slot_check.py D:\work\01\repo\01\slots → 全 PASS、RC=0（校验 7 个既有 manifest 样例，未改 01 线文件）
③ 预审表四台字段与两份母本逐项对照（贴对照表，hercules-s370 media_class 差 1 项据实登记）
```

## 四、遗留/未做
- 未建正式 manifest、未改 01 线文件、未注册槽位、未下载任何模拟器二进制。
- media_class 全部标 [需核实]，转正时以 342-E/342-S 评审口径关闭。
- emulators_registry 缺 openmsx 条目，转正时须补（本卡只登记）。
- 未做任何 git 操作。
