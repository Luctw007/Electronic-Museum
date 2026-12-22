# 任务 204-B（04 线）：design 78 时间轴墙第三批展项文案规格

> 编号：204-B（04 线·本轮编号 204 的 B 任务，与 204-A 同批配套）
> 性质：67 号《时间轴墙第二批展项文案规格》已出；第二批新机陆续产包（CDC 6600 已产、Cray-1 在产）。本任务产出**时间轴墙第三批展项文案规格**，覆盖第二批 6~11 台（CDC 6600 / Cray-1 / Apple IIe / Amiga 1000 / SPARCstation 1 / Nokia 8110）的展项卡片文案口径。**纯文档，不写代码、不改内容包。**

## 1. 适用账号

04 线体验账号（交互/UI/测试/文案）。

## 2. 前置（执行前必读，绝对路径）

- 第二批展项文案母本：`D:\work\04\repo\docs\design\67_时间轴墙第二批展项文案规格.md`
- 时间轴墙规格总纲：`D:\work\04\repo\docs\design\34_时间轴墙规格.md`
- 第二批定案表（6~11 台名录与年代）：`D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md`
- 研究卡（展项史实来源）：`D:\work\03\repo\docs\research\hall-mainframe\12_CDC6600.md`、`13_Cray1.md`、`D:\work\03\repo\docs\research\hall-personal-batch2\10_Amiga1000.md`、`11_AppleIIe.md`、`D:\work\03\repo\docs\research\hall-workstation\02_SPARCstation1.md`、`D:\work\03\repo\docs\research\hall-phone\02_Nokia8110_3310.md`
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（路径）

1. `D:\work\04\repo\docs\design\78_时间轴墙第三批展项文案规格.md`（去空白 ≥2500 字节）：6 台逐台展项卡片文案（年代/一句话/影响力/关联展品/「需核实」标注）+ 与 67 号第二批的编号衔接规则 + 与图鉴短卡字段对齐口径。
2. `D:\work\04\repo\docs\design\TASK-204-B_完成报告.md`（见第 7 章）。

## 4. 验收（必须贴日志）

1. 文件字节数自检（去空白 ≥2500），贴字节数。
2. 关键字自检：`Select-String` 命中 6 台机名各 ≥1 次，贴命中行。
3. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出。
4. 完成报告贴「与任务书的漂移」。

## 5. 红线

- 不下载任何 ROM/二进制/介质；纯文档，零联网。
- 不编造史实：文案以 03 线研究卡为准，无源处标「需核实」。
- 只改 04 目录（`docs\design\`），不碰 01/02/03/05 线。
- 不写代码、不改内容包/图鉴短卡/时间轴墙正文（只出规格）。
- 禁低质产出：6 台逐台齐、编号衔接明确；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算

≤ 240 积分。

## 7. 完成报告路径

`D:\work\04\repo\docs\design\TASK-204-B_完成报告.md`（贴第 4 章全部日志）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（推送由统筹统一收口）。
