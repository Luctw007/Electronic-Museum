# 任务 337-L：id_registry 月度审计 2027-05

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\id_registry_月度审计_2027-04.md（327-L 产物）
- D:\work\02\repo\tools\index\id_registry.py
- D:\work\02\repo\docs\第三批allocate预案_v1.md（267-A）
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\id_registry_月度审计_2027-05.md（新增，约 1400 字节）：
①registry 对账（条目总数 = 目录使用数 + 未使用 0 + 无重号，以实测为准）；
②前缀最大号清单（C-MF 84 / C-PC 208 / C-WS 54 / C-EC 13 / M-PD 69 / M-MP 171 / G-HC 95 / G-HH 56 /
G-AC 250 + 新增 G-AC 街机 / P-ST / P-PR，据实更新）；
③续号连续性判定（连续无跳号）；
④与第三批 allocate 预案（续号起点 85/209/55/14/70）+ 第四批在册 id 对账（一致、无漂移）。

## 4. 验收
对 id_registry 只读对账（无重号、rc=0）；
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 97/97 通过、RC=0（以实测为准）。
贴对账结果与门禁日志。

## 5. 红线
零联网零下载；对账数字以 registry 实值为准；不改 registry、不 allocate；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-337-L_完成报告.md

## 8. 自包含
本任务自包含：各前缀最大号基线、续号起点口径、对账命令、验收命令、红线均已给出；
若 registry 条数或最大号有漂移，据实登记并复核第三批续号起点是否受影响。
