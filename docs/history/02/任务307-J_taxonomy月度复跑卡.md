# 任务 307-J（02 线）：taxonomy 与 media_class 月度复跑卡

> 编号：TASK-307-J · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：302-J 已复跑（1583 条全落官方树、孤儿 0、media_class 覆盖 100%）。本任务**月度复跑**——taxonomy_check + media_class 覆盖率 + orphans 复测，确认目录增量后仍全落官方树、覆盖无缺口，**不改 taxonomy.md、不改 jsonl**。

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\taxonomy.md` —— 官方分类树母本。
2. `D:\work\02\repo\docs\taxonomy_media_class复跑卡_v1.md` —— 复跑卡 v1 基线。
3. `D:\work\02\repo\tools\index\taxonomy_check.py` —— 复跑脚本。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\taxonomy_media_class复跑卡_v2.md`：①taxonomy_check 复跑日志（条数 + 落树 + 孤儿）；②media_class 覆盖率统计（9 值含 none、无 mechanical）；③orphans 清单（0 孤儿预期）；④第四批/新增条目归类复核（计算机 6 + 通讯 4，不落 jsonl）。
- [ ] 静态验收：taxonomy 全落树、孤儿 0、rc=0。
- [ ] `D:\work\02\repo\docs\TASK-307-J_完成报告.md`。

> 边界：纯复跑 + 文档；不改 taxonomy.md、不改 jsonl。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\02\repo\tools\index\taxonomy_check.py` → 全落官方树内、孤儿 0、rc=0。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
3. 交付物自证：贴覆盖率统计 + orphans 清单（0 孤儿）+ 字节数（>1000）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；不改 taxonomy.md、不改 jsonl；覆盖率/orphans 以复跑实值为准、不臆造；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-307-J_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
