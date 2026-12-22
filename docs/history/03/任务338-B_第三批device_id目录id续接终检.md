# 任务 338-B（03 线）：第三批 device_id 与目录 id 续接口径终检 v1

> 编号：TASK-338-B · 所属：03 内容线 · 本轮 03 线共 20 个子任务（338-A~338-T）。
> 背景：323-A/B/C 已固化 10 台 device_id 与目录 id 续接预案，308 备忘已记 device_id 口径差异坑（manchester-mark-1 vs manchester-mark1、ti-994a vs ti-99-4a 等，以 02 线预案为准）。本卡做终检冻结，不重做口径卡、不改 jsonl、不 allocate。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\docs\research\第三批产包开产装配口径卡_v1.md` —— 323-A 产物（10 台 device_id + 六件套映射母本）。
2. `D:\work\03\repo\docs\research\第三批有模拟器4台装配口径深化_v1.md`、`第三批none6台装配口径与闸口基线_v1.md` —— 323-B/C 产物。
3. `D:\work\03\repo\docs\research\第三批研究卡路径与证据段登记表_v1.md` —— 328-B 产物（目录 id 续接预案母本）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\research\第三批device_id与目录id续接口径终检_v1.md`（≥2000 字节）：①10 台逐台 device_id 终检表（以 02 线 allocate 预案为准，标注口径差异项）；②目录 id 续接预案终检表（占位 0xx 待 allocate）；③「口径冻结」声明。
- [ ] `D:\work\03\repo\docs\TASK-338-B_完成报告.md`。

> 边界：只终检 + 冻结口径，不重做口径卡、不产包、不改 jsonl、不 allocate；device_id 有差异只登记「以 02 线预案为准」，不擅改。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → 无文件 SKIP(0)/有错 FAIL(1)，贴输出 + `INGEST_RC=0`。
3. （产包类任务才用 `--only pkg:<id>`，本任务纯文档无产包，不适用。）
4. 自证：贴交付物字节数（>2000）+ 10 台 device_id 终检表 + 口径差异标注 + 冻结声明行命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 只终检冻结，不重做口径卡、不改 jsonl、不 allocate、不代定案；device_id 差异一律「以 02 线预案为准」登记上报。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-338-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
