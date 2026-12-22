# 任务 307-K（02 线）：catalog_ref 五巡归档卡

> 编号：TASK-307-K · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：302-K 已四巡（REF-01~04 全 0、FAIL 0）。本任务**五巡归档**——catalog_ref_check 五巡，确认 REF 四查连续 FAIL 0、无新违规，**不改脚本、不改 jsonl**。

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\catalog_ref四巡归档_v1.md` —— 四巡基线。
2. `D:\work\02\repo\tools\validate\catalog_ref_check.py` —— 复跑脚本。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\catalog_ref五巡归档_v1.md`：①五巡日志（REF-01~04 全 0、FAIL 0、rc=0）；②稳定性声明（与四巡基线连续）；③时序差登记（他线新产包反链未回填窗口，`--no-ref-hard` 仅限过渡、不得跨轮）。
- [ ] 静态验收：五巡 REF-01~04 全 0、FAIL 0。
- [ ] `D:\work\02\repo\docs\TASK-307-K_完成报告.md`。

> 边界：纯复跑 + 归档文档；不改脚本、不改 jsonl、不改他线文件。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py` ×5 → 五巡 REF-01~04 全 0、FAIL 0、rc=0。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
3. 交付物自证：贴五巡日志 + 稳定性声明 + 字节数（>1000）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；不改脚本、不改 jsonl；五巡全 0 以实值为准、不臆造；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-307-K_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、两份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
