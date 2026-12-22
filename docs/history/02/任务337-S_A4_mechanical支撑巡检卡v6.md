# 任务 337-S：A-4 mechanical 支撑巡检卡 v6

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\A4_mechanical支撑巡检卡_v5.md（327-S 产物）
- D:\work\02\repo\docs\A4_mechanical开题预研卡_v1.md（302-Q）
- D:\work\02\repo\tools\index\taxonomy_check.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\A4_mechanical支撑巡检卡_v6.md（新增，约 1050 字节）：
①支撑条目巡检复核（目录条数、是否出现机械部件条目，以实测为准）；
②定义草案复核（mechanical 入枚举第 10 值、与 none 互斥）；
③触发条件判定（未触发，保持或据实更新）；
④不提前定义声明保持。

## 4. 验收
py -3.7 D:\work\02\repo\tools\index\taxonomy_check.py → 全落树、rc=0；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 97/97 通过、RC=0（以实测为准）。
贴两段日志。

## 5. 红线
零联网零下载；不落枚举、不改 jsonl、不提前定义 mechanical 子类；支撑条目「无」以目录实值为准；
只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-337-S_完成报告.md

## 8. 自包含
本任务自包含：支撑条目巡检口径、定义草案口径、触发条件判据、验收命令、红线均已给出；
若目录出现机械部件条目（触发条件满足），据实登记并提示可开题，但仍不提前落枚举。
