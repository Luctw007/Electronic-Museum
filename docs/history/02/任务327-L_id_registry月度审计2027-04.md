# 任务 327-L：id_registry 月度审计 2027-04

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\id_registry_月度审计_2027-03.md（322-L 产物）
- D:\work\02\repo\tools\index\id_registry.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\id_registry_月度审计_2027-04.md（新增，约 1350 字节）：
①registry 对账（1583 条 = 目录使用 1583、未使用 0、无重号）；②前缀最大号清单（C-MF 84 / C-PC 208 /
C-WS 54 / C-EC 13 / M-PD 69 / M-MP 171 / G-HC 95 / G-HH 56 / G-AC 250）；③续号连续性判定；④与第三批
allocate 预案 + 第四批在册 id 对账（一致、无漂移）。

## 4. 验收
对 id_registry 只读对账 → 1583 条、无重号、rc=0；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 77/77 通过、RC=0。
贴门禁日志与对账结果。

## 5. 红线
零联网零下载；对账数字以 registry 实值为准；不改 registry、不 allocate；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-327-L_完成报告.md

## 8. 自包含
本任务自包含：前缀最大号清单、对账口径、验收命令、红线均已给出；
若本轮回 registry 有变化据实修正前缀最大号与续号判定，否则滚动保留 2027-03 基线。
