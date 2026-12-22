# 任务 337-J：taxonomy 与 media_class 复跑卡 v7

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\taxonomy_media_class复跑卡_v6.md（327-J 产物）
- D:\work\02\repo\tools\index\taxonomy_check.py
- D:\work\02\repo\docs\taxonomy.md（只读）
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\taxonomy_media_class复跑卡_v7.md（新增，约 1150 字节）：
①taxonomy 复跑（条目全落树、孤儿 0、rc=0，以实测为准）；
②media_class 覆盖率 100%（9 值含 none）复核；
③新增包归树归类复核（335 轮街机归 G-AC、外设归 P-ST/P-PR 无异常，据实登记）；
④基线健康声明保持。

## 4. 验收
py -3.7 D:\work\02\repo\tools\index\taxonomy_check.py → 全落树、孤儿 0、rc=0；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 97/97 通过、RC=0（以实测为准）。
贴两段日志，报告条目总数与孤儿数。

## 5. 红线
零联网零下载；不改 taxonomy.md、不改 jsonl；覆盖率/orphans 以复跑实值为准；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-337-J_完成报告.md

## 8. 自包含
本任务自包含：taxonomy 复跑命令、media_class 9 值口径、游戏机/外设归树口径、验收命令、红线均已给出；
条目总数若有漂移，据实登记。
