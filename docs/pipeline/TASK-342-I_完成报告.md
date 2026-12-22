# TASK-342-I 完成报告

## 一、任务
复核 id_registry 台账与目录 1583 条的一致性：先 --help 确认命令面，再 --report 看各大类码统计，最后 verify 目录文件要求重复/越界/格式错 0。只读复核，不 allocate、不改 registry。

## 二、交付物
`D:\work\02\repo\docs\id_registry复核_342I.md`（新增）：
① --help 输出摘录（命令面确认：allocate/rebuild/verify + --report/--files）；
② --report 各大类码统计（A 148 / C 505 / E 0 / G 421 / M 306 / P 203 / X 0 / 无前缀 0，台账 1583 条）；
③ verify 五文件结果（扫描 1583 个 id：重复 0 / 格式错 0 / 越界 0，RC=0）；
④ 一致性结论（registry 1583 = 目录 1583、未使用 0；与 337-L 无漂移）。

## 三、验收证据（三段日志 + 退出码）
```
① id_registry.py --help → usage: id_registry.py [-h] [--report] [--files ...] {allocate,rebuild,verify} ...（RC=0）
② id_registry.py --report → A 148/C 505/E 0/G 421/M 306/P 203/X 0/无前缀 0；台账 1583 条 + 目录文件 0 个唯一 id（RC=0）
③ id_registry.py verify 五文件 → [verify] 扫描 1583 个 id：重复 0，格式错 0，越界 0（RC=0）
```

## 四、遗留/未做
- 未 allocate、未 rebuild、未改 registry.jsonl、未改目录 jsonl。
- 340 轮 5 新包目录 id 均真号在册（G-AC-000008/G-AC-000017/G-HH-000001/G-HH-000009/P-IN-000021），无需 allocate。
- 只读复核，未做任何 git 操作。
