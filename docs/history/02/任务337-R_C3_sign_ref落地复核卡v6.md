# 任务 337-R：C-3 sign_ref 落地复核卡 v6

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\sign_ref落地复核卡_v5.md（327-R 产物）
- D:\work\02\repo\docs\sign_ref权威id定义_v1.md（197-B）
- D:\work\02\repo\docs\sign_ref回填验收清单_v1.md（207-A）
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\sign_ref落地复核卡_v6.md（新增，约 1200 字节）：
①三线键现状复核（03 目录用 device_id、图鉴短卡用 S-xxx、04 tour 台本 sign_ref 未落地，据实更新）；
②前置判定（是否满足）；
③结论（不定义、不回填，保持）；
④不改存量键声明保持。

## 4. 验收
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 97/97 通过、RC=0（以实测为准）；
py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py → REF-01~04 全 0、FAIL 0。
贴两段日志。

## 5. 红线
零联网零下载；不回填、不改存量键、不改 jsonl；三线键现状以实值为准；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-337-R_完成报告.md

## 8. 自包含
本任务自包含：三线键现状口径、前置判定、回填清单路径、验收命令、红线均已给出；
若 04 线 tour 台本 sign_ref 已落地，据实更新前置判定，但仍按清单执行、不单方改键。
