# 任务 319-Q · Apple II 线设备目录 planned 巡检卡（apple-ii 27 号）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-Q · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯巡检卡（不回填、不改 jsonl）。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`（P-ST/P-IN/P-MO/P-PR 条目，只读）
- `D:\work\05\repo\content\apple-ii\meta.json`（disk_ii / game_port / cassette_ports 现状，只读）
- `D:\work\05\repo\docs\research\apple-ii\10_定稿决策.md`（外设口径母本）

## 3. 交付物
`D:\work\05\repo\docs\research\apple-ii\27_目录planned巡检卡.md`（≥2500 字节）。内容：家电外设目录与 Apple II 线相关候选分组巡检——①存储外设（P-ST-000001 软盘驱动器 / P-ST-000002 5.25 英寸软驱，disk_ii 已在 apple-ii 包内需注明）；②输入外设（P-IN-000013 摇杆 / P-IN-000008 游戏手柄）；③显示外设（P-MO-000001 CRT 显示器 / P-MO-000002 单色显示器）；④打印外设（P-PR-000001 点阵打印机）；每组标注条目状态/与 apple-ii 的挂接关系/是否已产包/候选建议。**纯巡检、不回填、不改 jsonl。**

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；四组候选逐项命中（实测目录 jsonl）
- [ ] 已产包项（disk_ii）与候选项区分清晰
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl

## 5. 红线
纯巡检、不回填、不改 jsonl；不下载 ROM/BIOS/二进制/贴图；清单实测、不臆造；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 500–650 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-Q_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含候选分组、目录前缀与红线，无需另查外部任务书即可执行。
