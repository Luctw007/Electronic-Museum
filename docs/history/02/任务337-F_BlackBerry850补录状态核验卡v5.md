# 任务 337-F：BlackBerry 850 补录状态核验卡 v5

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\BlackBerry850补录状态核验卡_v4.md（327-F 产物）
- D:\work\02\repo\docs\BlackBerry850目录补录预案_v1.md（302-D 产物）
- D:\work\02\repo\tools\index\id_registry.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\BlackBerry850补录状态核验卡_v5.md（新增，约 1150 字节）：
①补录现状实测再核验（通讯目录 BlackBerry 条目条数、850 是否已补录、M-MP-000172 是否已入册）；
②在册/待补声明（待补，责任 03 线，保持或据实更新）；
③联动声明（补录后第四批口径卡才能 10/10）；
④未补录不产包声明保持。

## 4. 验收
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 97/97 通过、RC=0（以实测为准）；
对 id_registry 只读复核 M-MP-000172 是否已入册。
贴门禁日志与入册核对结果。

## 5. 红线
零联网零下载；不代 03 线补录、不改 jsonl、不产包；补录现状以目录实值为准；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-337-F_完成报告.md

## 8. 自包含
本任务自包含：BlackBerry 850 目标 id（M-MP-000172）、补录责任线、联动结论、验收命令、红线均已给出；
若已补录，据实更新「在册」并联动 D/E 卡，否则滚动保留「待补」。
