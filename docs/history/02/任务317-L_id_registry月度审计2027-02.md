# 任务 317-L（02 线）：id_registry 月度审计 2027-02

> 编号：TASK-317-L · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：312-L 已出「id_registry 月度审计 2027-01」（registry 对账 + 前缀最大号 + 续号连续 + 与第三批 allocate 预案序号对账）。本任务滚动 **2027-02 审计**——复核 registry 对账 + 前缀最大号 + 续号连续性 + 与第三批 allocate 预案、第四批在册 id 再对账。**不改 registry、不 allocate、不改 jsonl。**

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\id_registry_月度审计_2027-01.md` —— 上期审计母本（312-L）。
2. `D:\work\02\repo\tools\index\id_registry.py` —— 只读对账脚本。
3. `D:\work\02\repo\docs\第三批allocate预案_v1.md` —— 续号起点预案（另参第四批allocate预案_v1.md）。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\id_registry_月度审计_2027-02.md`：①registry 对账（registry 条数 = 目录使用条数、未使用 0、无重号）；②前缀最大号清单（C-MF/C-PC/C-WS/C-EC/M-PD/M-MP/G-HC/G-AC 实测）；③续号连续性判定；④与第三批 allocate 预案 + 第四批 9 台在册 id 对账（一致/漂移登记）。
- [ ] 静态验收：catalog_ref REF-01~04 全 0、FAIL 0。
- [ ] `D:\work\02\repo\docs\TASK-317-L_完成报告.md`。

> 边界：纯审计 + 文档；不改 registry、不 allocate、不改 jsonl。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\02\repo\tools\index\id_registry.py`（只读对账）→ rc=0。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 67/67 或更高全 PASS、rc=0。
3. 交付物自证：贴对账表 + 前缀最大号清单 + 预案对账结论 + 字节数（>1000）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；对账数字以 registry 实值为准、未臆造；不改 registry、不 allocate；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-317-L_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
