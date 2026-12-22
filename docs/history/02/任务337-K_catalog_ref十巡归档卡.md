# 任务 337-K：catalog_ref 十巡归档卡

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\catalog_ref九巡归档_v1.md（327-K 产物）
- D:\work\02\repo\tools\validate\catalog_ref_check.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\catalog_ref十巡归档_v1.md（新增，约 1200 字节）：
①十巡日志表（承九巡 + 本轮 1 巡，内容包数 / 目录行数，REF-01~04 全 0，FAIL 0，以实测为准）；
②稳定性声明（与九巡基线连续）；
③时序差登记「无」或据实登记；
④镜像清零后无缺失窗口声明保持。

## 4. 验收
py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py ×N（本任务实际跑 1 巡并入档）→ REF-01~04 全 0、
FAIL 0、rc=0；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 97/97 通过、RC=0（以实测为准）。
贴 catalog_ref 日志与门禁日志。

## 5. 红线
零联网零下载；不改脚本、不改 jsonl；巡检结果以实测为准；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-337-K_完成报告.md

## 8. 自包含
本任务自包含：十巡归档口径（承九巡）、稳定性判据、时序差登记口径、验收命令、红线均已给出；
若 REF 四查出现非 0，据实登记并标注根因与责任线，不得降级掩盖。
