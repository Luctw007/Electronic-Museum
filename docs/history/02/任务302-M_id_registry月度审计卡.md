# 任务 302-M（02 线）：id_registry 月度审计卡（2026-11）

> 编号：TASK-302-M · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：id_registry 已有 2026-11 月度审计（123 全量审计 + 162-A 重建），本任务续做 11 月审计——续号连续性、前缀最大号、无重号/无跳号复核，**不改 registry、不 allocate**。

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\id_registry_月度审计_2026-11.md` —— 审计母本。
2. `D:\work\02\repo\tools\index\id_registry.py` —— registry 读写与续号规则。
3. `D:\work\02\repo\docs\id续号规则核对_v1.md` —— 续号规则核对（292-E 产物）。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\id_registry_月度审计_2026-11b.md`：①registry 全量对账（registry 1583 = 目录使用 1583，无未使用/无重号）；②各前缀最大号清单（C-MF/C-PC/C-WS/C-EC/M-PD/G-HC/M-MP 等）；③续号连续性核对（无跳号）；④第三/四批 allocate 预案序号与 registry 现状对账。
- [ ] 静态验收：registry 对账 0 漂移 + 无重号声明。
- [ ] `D:\work\02\repo\docs\TASK-302-M_完成报告.md`。

> 边界：纯审计 + 文档；不改 registry、不 allocate、不改目录 jsonl。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\02\repo\tools\index\id_registry.py`（只读对账子命令，贴 registry 条数 + 前缀最大号输出）→ rc=0。
2. `py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0、rc=0。
3. 交付物自证：贴对账表 + 前缀最大号清单 + 字节数（>1000）。
4. 改动清单自证：只新增 2 份 md，未改 registry/他线。

## 5. 红线
零联网、零下载；不改 registry、不 allocate、不改目录 jsonl；对账数字以 registry 实值为准，不臆造「无跳号」；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-302-M_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
