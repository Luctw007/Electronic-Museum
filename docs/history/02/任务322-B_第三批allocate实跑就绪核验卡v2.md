# 任务 322-B：第三批 allocate 实跑就绪核验卡 v2

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\第三批allocate实跑就绪核验卡_v1.md（317-B 产物）
- D:\work\02\repo\docs\第三批allocate预案_v1.md（267-A 产物）
- D:\work\02\repo\tools\index\id_registry.py
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
D:\work\02\repo\docs\第三批allocate实跑就绪核验卡_v2.md（新增，约 1750 字节）：
①演练 vs 实跑差异核对表复核（py -3.7 可用 / registry 写入路径 / 续号实算 / 幂等与回滚预判，均无差异，
幂等风险登记保持）；②5 组命令最终执行顺序清单复核（C-MF-000085 / C-PC-000209~214 / C-WS-000055 /
C-EC-000014 / M-PD-000070，各组目录归属 + 反链回填责任 03 线）；③「点头 + 01 登记后一键执行」触发声明复核；
④不 allocate、不改 registry 声明保持。

## 4. 验收
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 73/73 通过、RC=0；
对 id_registry 只读复核 5 组续号起点（85/209/55/14/70）与 registry 实值一致、无重号。
贴门禁日志与续号起点核对结果。

## 5. 红线
零联网零下载；只核验、不实际 allocate、不改 registry、不改 jsonl；续号以 id_registry 实算为准；
只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-322-B_完成报告.md

## 8. 自包含
本任务自包含：5 组续号起点、目录归属、反链责任、验收命令、红线均已给出；
续号起点若与 317-B 相比有漂移，据实登记并标注「以 registry 实值为准」。
