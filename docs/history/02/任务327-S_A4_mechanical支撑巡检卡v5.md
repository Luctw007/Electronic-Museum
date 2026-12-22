# 任务 327-S：A-4 mechanical 支撑巡检卡 v5

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\A4_mechanical支撑巡检卡_v4.md（322-S 产物）
- D:\work\02\repo\tools\index\taxonomy_check.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\A4_mechanical支撑巡检卡_v5.md（新增，约 1050 字节）：
①支撑条目巡检复核（目录 1583 条无机械部件条目）；②定义草案复核（mechanical 入枚举第 10 值、
与 none 互斥）；③触发条件判定（未触发）；④不提前定义声明保持。

## 4. 验收
py -3.7 D:\work\02\repo\tools\index\taxonomy_check.py → 1583 条全落树、rc=0；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 77/77 通过、RC=0。
贴两段日志。

## 5. 红线
零联网零下载；不落枚举、不改 jsonl、不提前定义 mechanical 子类；支撑条目「无」以目录实值为准；
只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-327-S_完成报告.md

## 8. 自包含
本任务自包含：支撑条目巡检口径、定义草案、触发条件、验收命令、红线均已给出；
若机械设备已开题且目录出现机械部件条目，据实更新触发判定，否则滚动保留「不提前定义」。
