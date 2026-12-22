# 任务 327-P：ROADMAP 里程碑盘点 v7

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\ROADMAP里程碑盘点_v6.md（322-P 产物）
- D:\work\01\repo\01\scripts\verify_all.py
- D:\work\02\repo\tools\validate\catalog_ref_check.py

## 3. 交付物
D:\work\02\repo\docs\ROADMAP里程碑盘点_v7.md（新增，约 1250 字节）：
①1.0 三判据达成度滚动（内容包 69 / 门禁 77/77 + 四厅台本草案齐 + 槽位≥5 真跑最大缺口）；
②剩余里程碑清单（第三批点头、第四批 BlackBerry 850、B-4 实测、F-13、A-4/C-3）；③偏差登记
（内容包 65→69、游戏机线 25→29 包）；④结论（三判据不变）。

## 4. 验收
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 77/77 通过、RC=0；
py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py → REF-01~04 全 0、FAIL 0。
贴两段日志。

## 5. 红线
零联网零下载；达成度以实值为准；不改变三项完成判据与任务量估算；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-327-P_完成报告.md

## 8. 自包含
本任务自包含：三判据达成度口径、剩余里程碑清单、验收命令、红线均已给出；
若本轮回内容包/门禁数变化据实修正偏差登记，否则滚动保留 69 包/77 项基线。
