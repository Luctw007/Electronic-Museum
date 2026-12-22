# 任务 317-B（02 线）：第三批 allocate 实跑就绪核验卡

> 编号：TASK-317-B · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：312-B 已做 5 组 allocate 命令 dry-run 演练（结论一致、无撞号）。本任务**再推进一步**——核对 dry-run 演练与实跑环境的差异（py -3.7 可用性 / registry 写入路径 / 续号实算重算 / 幂等与回滚预判），产出「点头 + 01 登记后一键执行」的最终执行清单。**不实际 allocate、不改 registry、不改 jsonl。**

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\第三批allocate命令演练卡_v1.md` —— 312-B 演练卡（5 组命令 dry-run 记录）。
2. `D:\work\02\repo\docs\第三批allocate预案_v1.md` —— 267-A 预案母本。
3. `D:\work\02\repo\tools\index\id_registry.py` —— allocate 子命令与 dry-run 入口（只读核验）。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\第三批allocate实跑就绪核验卡_v1.md`：①演练 vs 实跑差异核对表（py -3.7 可用性 / registry 写入路径 / 续号实算 / 幂等与回滚预判）；②5 组命令最终执行顺序清单（C-MF-000085 / C-PC-000209~214 / C-WS-000055 / C-EC-000014 / M-PD-000070，各组目录归属与反链回填责任）；③「点头 + 01 登记后一键执行」触发声明；④不 allocate、不改 registry 声明。
- [ ] 静态验收：catalog_ref REF-01~04 全 0、FAIL 0。
- [ ] `D:\work\02\repo\docs\TASK-317-B_完成报告.md`。

> 边界：纯就绪核验卡；不实际 allocate、不改 registry、不改 jsonl。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 67/67 或更高全 PASS、rc=0。
2. `py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0、rc=0。
3. 交付物自证：贴差异核对表 + 5 组执行顺序清单 + 触发声明 + 字节数（>1200）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；只核验、不实际 allocate、不改 registry、不改 jsonl；续号以 id_registry 实算为准、未臆造；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-317-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
