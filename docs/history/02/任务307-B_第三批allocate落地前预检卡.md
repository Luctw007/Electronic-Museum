# 任务 307-B（02 线）：第三批 allocate 落地前预检卡

> 编号：TASK-307-B · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：用户点头 + 01 登记后，02 线将执行 5 组 allocate（C-MF/C-PC/C-WS/C-EC/M-PD）。本任务在 allocate 落地前做**只读预检**——对 5 组前缀最大号只读对账，确认与 297-B 执行卡续号起点一致、无撞号，把 allocate 风险降到零，**不实际 allocate**。

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\第三批定案执行卡_v1.md` —— 续号实算规则与起点表。
2. `D:\work\02\repo\docs\第三批allocate预案_v1.md` —— 分组与执行清单。
3. `D:\work\02\repo\tools\index\id_registry.py` —— 只读对账脚本（不执行 allocate 子命令）。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\第三批allocate落地前预检卡_v1.md`：①5 组前缀（C-MF/C-PC/C-WS/C-EC/M-PD）当前最大号只读对账表；②续号起点核对（vs 297-B 执行卡起点）+ 撞号风险判定；③allocate 命令清单（5 条）预演（仅列不执行）；④仅限「点头 + 01 登记」后执行的触发声明。
- [ ] 静态验收：catalog_ref REF-01~04 全 0、FAIL 0。
- [ ] `D:\work\02\repo\docs\TASK-307-B_完成报告.md`。

> 边界：纯只读预检卡；不实际 allocate、不改 registry、不改 jsonl。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
2. `py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0、rc=0。
3. 交付物自证：贴 5 组最大号对账表 + 撞号判定「无」+ 命令清单命中 + 字节数（>1200）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；只读对账、不实际 allocate、不改 registry、不改 jsonl；序号以 id_registry 实算为准、未臆造；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-307-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
