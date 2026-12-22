# TASK-347-K 完成报告

## 一、任务
把 342-Q「预留方案态」增补稿并入槽位契约章，推进 v0.5 草案定稿。定稿只改 02 侧契约文档，不建 manifest、不改 01 线文件。

## 二、交付物
`D:\work\02\repo\docs\规范v0.5_槽位契约章定稿.md`（新增，定稿；不改母本草案 44088 字节）：
① 并入「预留方案态」增补稿（槽位四态 + 预留不声称可玩不下发二进制 + 先写 manifest 后补后端是规范内行为）；
② 第三批四台逐台预留登记保留（hercules-s370/openmsx-msx2/mini-vmac-macplus/86box-pcxt，dedicated 预留、二进制不进仓）；
③ 复核现状表保持（backend_type/media_class 枚举、v0.6.2 单一真相源、media_classes none 为正式合法枚举 191-A/B）；
④ 转正路径保持（点头后按第二批 SIMH 先例一步建 manifest 转正）。

## 三、验收证据
```
① 定稿引用 v0.5 草案章节号（§2.5/§3.3/§8.2/§10 Q4）并贴并入对照。
② slot_check.py --help → usage: slot_check.py [-h] [--json] slots_root（SV-01~05）
③ tests/run_tests.py → PASS 21，FAIL 0
④ 母本 规范v0.5_槽位契约章草案.md 字节数 44088 未变
```

## 四、遗留/未做
- 未改母本草案原文、未建 manifest、未改 01 线文件；定稿以 342-Q 增补稿为事实基准，未新增字段口径。
- 未做任何 git 操作。
