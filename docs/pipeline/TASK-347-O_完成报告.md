# TASK-347-O 完成报告

## 一、任务
接 342-N 滚动：在 347-I 补录 registry 缺条目后，复跑三方对照，确认 30→34 条补录已同步、差异收窄。只读对照，不改 01 线与其它信息侧文件。

## 二、交付物
`D:\work\02\repo\docs\模拟器清单同步_347O.md`（新增）：
① 三方对照表滚动（registry 34 条 ↔ 模拟器清单 ↔ 槽位 7 manifest / 预留 / 未登记）；
② 差异收窄登记（上轮 4 项缺口 openmsx + SIMH 三台全部勾销）；
③ 槽位现状实测（7 manifest + 第三批四台预留维持）；
④ 第二批 SIMH 三台已转正 dry-run、registry 已同步（347-I）；
⑤ 剩余同步建议（其它信息侧清单 md 待 gen_emulator_doc.py 重跑同步到 34，另卡执行）。

## 三、验收证据
```
① 三份母本关键行：模拟器清单 30 条目（自动生成）、registry 34 条（json 实测 len=34）、槽位目录 7 manifest。
② catalog_ref_check → REF-01~04 全 0、FAIL 0、RC=0
```

## 四、遗留/未做
- 未改 emulators_registry.json/md（347-I 已改，本卡只核对）、未改 01 线文件。
- 其它信息侧清单 md 重跑同步属另卡，本卡只登记。
- 未做任何 git 操作。
