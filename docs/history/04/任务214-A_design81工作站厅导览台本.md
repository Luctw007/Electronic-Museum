# 任务 214-A（04 线）：design 81 工作站厅导览台本（SPARCstation 1 + NeXT）

> 编号：214-A（04 线·本轮编号 214 的 A 任务，与 214-B 同批配套）
> 性质：第二批第 10 台 SPARCstation 1 归工作站厅；本任务产出**工作站厅导览台本**，覆盖 SPARCstation 1（213-A 在产）与 NeXT（既有包）双展项，对齐 22 号大型机厅台本体例。**纯文档，不写代码、不改内容包。**

## 1. 适用账号

04 线体验账号（交互/UI/测试/音频/导览台本）。

## 2. 前置（执行前必读，绝对路径）

- 同构台本体例：`D:\work\04\repo\docs\design\22_大型机厅导览台本_v1.md`、`D:\work\04\repo\docs\design\74_超级计算机厅导览台本_v1.md`
- 工作站厅展呈叙事来源（03 线研究卡）：`D:\work\03\repo\docs\research\hall-workstation\02_SPARCstation1.md`、`D:\work\03\repo\docs\research\hall-workstation\01_NeXT.md`
- 定案表（工作站厅归属）：`D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md`
- 用例编号台账：`D:\work\04\repo\docs\design\47_四厅用例总表.md`
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（路径）

1. `D:\work\04\repo\docs\design\81_工作站厅导览台本_v1.md`（去空白 ≥2500 字节）：动线 + SPARCstation 1（RISC 走向桌面 / Sun 黄金年代）与 NeXT（乔布斯 NeXT 叙事）双展项讲解词 + 与图鉴/时间轴墙衔接点。
2. `D:\work\04\repo\docs\design\TASK-214-A_完成报告.md`（见第 7 章）。

## 4. 验收（必须贴日志）

1. 文件字节数自检（去空白 ≥2500），贴字节数。
2. 关键字自检：`Select-String` 命中「SPARCstation」「NeXT」「导览」「站」等，贴命中行。
3. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出。
4. 完成报告贴「与任务书的漂移」。

## 5. 红线

- 不下载任何 ROM/二进制/介质；纯文档，零联网。
- 不编造史实：讲解词以 03 线研究卡为准，无源处标「需核实」。
- 只改 04 目录（`docs\design\`），不碰 01/02/03/05 线。
- 不写代码、不改内容包/图鉴短卡/时间轴墙正文（只出台本）。
- 禁低质产出：双展项齐、判据可执行；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算

≤ 240 积分。

## 7. 完成报告路径

`D:\work\04\repo\docs\design\TASK-214-A_完成报告.md`（贴第 4 章全部日志）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（推送由统筹统一收口）。
