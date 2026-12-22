# 任务 318-A（03 线）：第三批 annotations 素材落地备底 v1

> 编号：TASK-318-A · 所属：03 内容线 · 本轮 03 线共 20 个子任务（318-A~318-T）。
> 背景：313-B~E 已出第三批 10 台 encyclopedia 文本初稿，308 已出第三批 annotations 素材预填卡。本任务把预填卡深化为「落地备底」：逐台把部件映射转成 role/flow 标注文本草案，供用户点头后 05 装配 `annotations.json` 直接取用。只改 03 目录，纯文本备料，不写 content/<id>/、不产包。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\docs\research\第三批annotations素材预填卡_v1.md` —— 308 产物（10 台 L0/L1/L2/L3 映射母本）。
2. `D:\work\03\repo\docs\research\第四批annotations素材落地备底_v1.md` —— 313-G 产物（第四批体例参照，role/flow 草案格式）。
3. `D:\work\03\repo\docs\research\第三批产包内容侧启动编排卡_v1.md` —— 313-A 产物（生产顺序 + 五件分工）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\research\第三批annotations素材落地备底_v1.md`（≥2500 字节）：10 台逐台 role/flow 标注文本草案（role 20–200 字含「在整机」；flow ≥10 条叙事锚点）；「需核实」不进 role/flow（R-060）；每台映射回研究卡证据编号（S119–S136 段）。
- [ ] `D:\work\03\repo\docs\TASK-318-A_完成报告.md`。

> 边界：只写 docs 备料文本，不写 content/<id>/annotations.json、不产包、不改 jsonl、不 allocate、不代点头。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. 自证：贴交付物字节数（>2500）+ 10 台逐台表 + R-060 落点声明行命中 + 证据编号段命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 「需核实」只进正文与 THIRD_PARTY，不进 role/flow（R-060）。
- 产包过 02 线 validate：本任务只出标注文本草案，不写 content/<id>/、不代产包、不 allocate、不代点头。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-318-A_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
