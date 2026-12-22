# 任务 327-F：BlackBerry 850 补录状态核验卡 v4

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\BlackBerry850补录状态核验卡_v3.md（322-F 产物）
- D:\work\02\repo\docs\BlackBerry850目录补录预案_v1.md（302-D 产物）
- D:\work\02\repo\tools\index\id_registry.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\BlackBerry850补录状态核验卡_v4.md（新增，约 1200 字节）：
①补录现状实测再核验（通讯目录 BlackBerry 条目、850 是否存在、M-MP-000172 是否入册）；②在册/待补声明
（待补，责任 03 线）；③联动声明（补录后第四批口径卡才能 10/10）；④未补录不产包声明保持。

## 4. 验收
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 77/77 通过、RC=0；
对 id_registry 只读复核 M-MP-000172 是否入册。
贴门禁日志与入册核对结果。

## 5. 红线
零联网零下载；不代 03 线补录、不改 jsonl、不产包；补录现状以目录实值为准；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-327-F_完成报告.md

## 8. 自包含
本任务自包含：目标 id（M-MP-000172）、补录现状口径、联动关系、验收命令、红线均已给出；
若 03 线已补录，据实登记「已补」并联动 D/E 卡，否则滚动保留「待补」。
