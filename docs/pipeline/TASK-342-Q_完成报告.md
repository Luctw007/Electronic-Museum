# TASK-342-Q 完成报告

## 一、任务
复核槽位契约文档现状，并增补「预留方案态」（未建 manifest 的第三批四台）契约表述，产出增补稿。只产增补稿，不建正式 manifest、不改主文档。

## 二、交付物
`D:\work\02\repo\docs\槽位契约v0.5增补_预留方案态.md`（新增，增补稿）：
① 复核现状——v0.5 草案 backend_type/media_class 枚举与「预留位」既有表述（§2.5/§3.3/§8.2/§10 Q4）、v0.6.2 单一真相源、media_classes none 为正式合法枚举（191-A/B）；
② 增补「预留方案态」契约表述——槽位四态（未建 manifest / manifest+module=null reserved / dry-run / live）+ 预留不声称可玩不下发二进制 + 先写 manifest 后补后端是规范内行为；
③ 第三批四台逐台预留登记（hercules-s370/openmsx-msx2/mini-vmac-macplus/86box-pcxt，backend_type dedicated 预留、二进制不进仓）；
④ 转正路径（点头后按第二批 SIMH 先例一步建 manifest 转正）。

## 三、验收证据
```
① 增补稿引用 v0.5 草案章节号（§2.4/§2.5/§2.8/§2.9、§3.3、§8.2、§10 Q4）并贴对照。
② slot_check.py --help → usage: slot_check.py [-h] [--json] slots_root（SV-01~05）。
③ tests/run_tests.py → PASS 21，FAIL 0。
```

## 四、遗留/未做
- 未改 规范v0.5_槽位契约章草案.md 原文、未建 manifest、未改 01 线文件。
- 「预留方案态」为增补稿，是否并入 v0.5 正文由统筹裁决后另卡执行。
- 未做任何 git 操作。
