# 任务 302-J（02 线）：taxonomy 与 media_class 覆盖率复跑卡

> 编号：TASK-302-J · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：目录持续扩至 1583 条 + 第三/四批新条目候选，taxonomy 树与 media_class 覆盖率（CC-10）待复跑复核；本任务复跑 taxonomy_check + media_class 覆盖统计，**不改 taxonomy.md 原文、不改目录 jsonl**。

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\taxonomy.md` —— 分类树母本（只读）。
2. `D:\work\02\repo\docs\CC-10规则草案_media_class覆盖率.md` —— media_class 覆盖率规则。
3. `D:\work\02\repo\tools\index\taxonomy_check.py` —— 复跑脚本。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\taxonomy_media_class复跑卡_v1.md`：①taxonomy_check 复跑日志（退出码 + 树冲突 0）；②media_class 覆盖率统计（9 值含 none 命中 + 覆盖率百分比）；③orphans/未分类条目清单（如 taxonomy_orphans 口径）；④第四批 10 台候选条目 media_class 归类建议（不落 jsonl）。
- [ ] 静态验收：taxonomy_check rc=0 + 覆盖率实算。
- [ ] `D:\work\02\repo\docs\TASK-302-J_完成报告.md`。

> 边界：纯复跑 + 文档；不改 taxonomy.md 原文、不改目录 jsonl、不改校验器代码。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\02\repo\tools\index\taxonomy_check.py` → 冲突 0、rc=0（贴日志）。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
3. 交付物自证：贴覆盖率统计 + orphans 清单 + 字节数（>1000）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；不改 taxonomy.md 原文、不改目录 jsonl、不改校验器代码；覆盖率/orphans 以复跑实值为准，不臆造「全绿」；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-302-J_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
