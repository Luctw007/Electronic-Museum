# 任务 318-B（03 线）：第三批 THIRD_PARTY 三件套备底 v1

> 编号：TASK-318-B · 所属：03 内容线 · 本轮 03 线共 20 个子任务（318-A~318-T）。
> 背景：318-A 已出第三批 annotations 落地备底。本任务补齐第三批 10 台 THIRD_PARTY 清册备底（许可分档/来源 URL/说明 + ROM 红线声明），供点头后 05 装配 `THIRD_PARTY.md`。有模拟器 4 台（System/370、MSX2、Macintosh Plus、IBM PC XT）记候选模拟器许可，none 6 台记「无第三方资产」。只改 03 目录，纯文本备料，不产包、不改 jsonl。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\content\commodore64\THIRD_PARTY.md` —— 已完成产包体例参照（清册表头 + 声明格式）。
2. `D:\work\03\repo\docs\research\第三批有模拟器4台许可红线复核_v1.md` —— 308 产物（hercules QPL / openmsx GPLv2 / mini-vmac / 86Box 许可口径）。
3. `D:\work\03\repo\docs\research\第三批产包内容侧启动编排卡_v1.md` —— 313-A 产物（五件分工 + 10 台名单）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\research\第三批THIRD_PARTY三件套备底_v1.md`（≥2200 字节）：10 台逐台清册草案（资产/类型/许可分档/来源 URL/获取日期/说明）；有模拟器 4 台逐台记候选模拟器（licensed + 需核实）、none 6 台记「无第三方资产」；每台附 ROM 红线声明（未下载/未提供/清单级引用）。
- [ ] `D:\work\03\repo\docs\TASK-318-B_完成报告.md`。

> 边界：只写 docs 备料文本，不写 content/<id>/THIRD_PARTY.md、不产包、不改 jsonl、不下载任何模拟器/ROM、不代点头。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. 自证：贴交付物字节数（>2200）+ 10 台清册表 + 有模拟器 4 台许可分档命中 + ROM 红线声明行命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 模拟器许可口径照抄 308 复核卡（hercules QPL / openmsx GPLv2 / mini-vmac / 86Box GPLv2），不自行改判、不下载。
- 产包过 02 线 validate：本任务只出清册备底，不写 content/<id>/、不代产包、不 allocate、不代点头。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-318-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、两条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
