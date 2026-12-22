# 任务 302-K（02 线）：catalog_ref 四巡归档卡

> 编号：TASK-302-K · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：catalog_ref 长期 FAIL 0（292-F 三巡归档后），本任务续做四巡复跑归档 + 镜像积压期稳定性声明，**不改脚本、不改目录 jsonl**。

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\catalog_ref三巡归档_v1.md` —— 三巡归档母本。
2. `D:\work\02\repo\tools\validate\catalog_ref_check.py` —— REF 四查脚本。
3. `D:\work\02\repo\docs\1x待办清单_v1.md` —— §九·补 家电影音目录扫描口径（跨线时序差口径）。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\catalog_ref四巡归档_v1.md`：①四巡复跑日志（REF-01 悬空 0 / REF-02 反链缺失 0 / REF-03 台账漂移 registry=目录使用 / REF-04 形态非法 0）；②稳定性声明（连续四轮全 0）；③已知时序差登记（四包镜像未同步不影响 catalog_ref 判定，因扫目录+registry 台账非扫镜像 content）。
- [ ] 静态验收：连续四巡 FAIL 0 + 稳定性声明。
- [ ] `D:\work\02\repo\docs\TASK-302-K_完成报告.md`。

> 边界：纯复跑 + 文档；不改脚本、不改目录 jsonl、不产包。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py` → 连续四巡 REF-01~04 全 0、FAIL 0、rc=0（贴四巡日志）。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
3. 交付物自证：贴四巡日志 + 稳定性声明 + 字节数（>1000）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；不改脚本、不改目录 jsonl、不产包；REF 四查结果以复跑实值为准，不臆造「全绿」；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-302-K_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
