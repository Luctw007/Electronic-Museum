# 任务 307-L（02 线）：id_registry 续号审计卡

> 编号：TASK-307-L · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：302-M 已审（registry 1583 = 目录使用 1583、无重号、续号连续）。本任务**续号审计**（下一轮）——对账 + 前缀最大号 + 续号连续性 + 与第三批 allocate 预案序号对账，为 allocate 落地做最后校验，**不改 registry、不 allocate**。

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\id_registry_月度审计_2026-11b.md` —— 上轮审计基线。
2. `D:\work\02\repo\docs\第三批allocate预案_v1.md` —— 5 组续号预案。
3. `D:\work\02\repo\tools\index\id_registry.py` —— 只读对账脚本。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\id_registry_月度审计_2026-12.md`：①registry 条数 = 目录使用条数对账；②前缀最大号清单（C-MF/C-PC/C-WS/C-EC/M-PD 等）；③续号连续性 + 无重号判定；④与第三批 allocate 预案序号对账（一致/漂移登记）。
- [ ] 静态验收：id_registry 只读对账条数一致、rc=0。
- [ ] `D:\work\02\repo\docs\TASK-307-L_完成报告.md`。

> 边界：纯审计 + 文档；不改 registry、不 allocate、不改 jsonl。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\02\repo\tools\index\id_registry.py`（只读对账）→ registry 条数 = 目录使用条数、rc=0。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
3. 交付物自证：贴对账表 + 前缀最大号清单 + 字节数（>1000）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；不改 registry、不 allocate、不改 jsonl；对账数字以 registry 实值为准；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-307-L_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
