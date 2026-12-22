# 任务 327-K：catalog_ref 九巡归档卡

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\catalog_ref八巡归档_v1.md（322-K 产物）
- D:\work\02\repo\tools\validate\catalog_ref_check.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\catalog_ref九巡归档_v1.md（新增，约 1200 字节）：
①九巡日志表（承八巡 + 本轮 1 巡，69 包/1583 行，REF-01~04 全 0，FAIL 0）；②稳定性声明（与八巡基线
连续）；③时序差登记「无」；④镜像清零后无缺失窗口声明保持。

## 4. 验收
py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py → REF-01~04 全 0、FAIL 0、rc=0；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 77/77 通过、RC=0。
贴两段日志，报告内容包数与目录条目行数。

## 5. 红线
零联网零下载；不改脚本、不改 jsonl；巡检结果以实测为准；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-327-K_完成报告.md

## 8. 自包含
本任务自包含：九巡口径、巡检命令、验收命令、红线均已给出；
若本轮回内容包数变化据实修正包数/行数并登记，否则滚动保留 69 包/1583 行基线。
