# 任务 312-B（02 线）：第三批 allocate 命令演练卡

> 编号：TASK-312-B · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：307-B 已出「第三批 allocate 落地前预检卡」（5 组前缀最大号只读对账、无撞号）。本任务在 307-B 基础上**再推进一步**——把 267-A allocate 预案的 5 条命令做 **dry-run 演练**（仅打印假设执行结果、不写 registry），验证命令语法与续号起点在实跑脚本上的一致性，把「点头后一键执行」的风险降到零。**不实际 allocate、不改 registry。**

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\第三批allocate预案_v1.md` —— 5 组 allocate 命令清单母本。
2. `D:\work\02\repo\docs\第三批allocate落地前预检卡_v1.md` —— 307-B 最大号对账基线。
3. `D:\work\02\repo\tools\index\id_registry.py` —— allocate 子命令与 dry-run 入口（只读演练）。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\第三批allocate命令演练卡_v1.md`：①5 组命令逐条 dry-run 演练记录（C-MF-000085 / C-PC-000209~214 / C-WS-000055 / C-EC-000014 / M-PD-000070，续号=最大号+1）；②演练结论（假设执行结果与 307-B 预检一致、无撞号）；③「仅点头 + 01 登记后执行」的触发声明；④不落地声明。
- [ ] 静态验收：catalog_ref REF-01~04 全 0、FAIL 0。
- [ ] `D:\work\02\repo\docs\TASK-312-B_完成报告.md`。

> 边界：纯 dry-run 演练；不实际 allocate、不改 registry、不改 jsonl。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 61/61 或更高全 PASS、rc=0。
2. `py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0、rc=0。
3. 交付物自证：贴 5 组 dry-run 演练记录 + 演练结论「一致」+ 不落地声明 + 字节数（>1200）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；只 dry-run 演练、不实际 allocate、不改 registry、不改 jsonl；续号以 id_registry 实算为准、未臆造；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-312-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
