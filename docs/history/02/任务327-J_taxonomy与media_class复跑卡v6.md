# 任务 327-J：taxonomy 与 media_class 复跑卡 v6

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\taxonomy_media_class复跑卡_v5.md（322-J 产物）
- D:\work\02\repo\tools\index\taxonomy_check.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\taxonomy_media_class复跑卡_v6.md（新增，约 1150 字节）：
①taxonomy 复跑（1583 条全落树、孤儿 0、rc=0）；②media_class 覆盖率 100%；③新增包归树归类复核
（游戏机新包归 G-AC/G-HH 无异常）；④基线健康声明。

## 4. 验收
py -3.7 D:\work\02\repo\tools\index\taxonomy_check.py → 1583 条全落树、孤路径 0、rc=0；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 77/77 通过、RC=0。
贴两段日志。

## 5. 红线
零联网零下载；不改 taxonomy.md、不改 jsonl；覆盖率/orphans 以复跑实值为准；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-327-J_完成报告.md

## 8. 自包含
本任务自包含：taxonomy/media_class 复跑命令、覆盖口径、验收命令、红线均已给出；
若 05 线本轮回新增包，据实复核其归树/归类并登记，否则滚动保留 1583 条基线。
