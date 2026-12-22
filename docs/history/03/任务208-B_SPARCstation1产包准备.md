# 任务 208-B（03 线）：第二批第 10 台 SPARCstation 1 产包准备（QEMU 需核实口径卡）

> 编号：208-B（03 线·本轮编号 208 的 B 任务，与 208-A 同批配套）
> 性质：第二批第 10 台 SPARCstation 1 的**产包准备**（口径卡），供后续产包领取。研究卡 `02_SPARCstation1.md`（证据 S113–S115）已由 193-B 就绪；模拟器 **QEMU sparc（需核实，SunOS/Solaris 镜像红线）**。本任务把「QEMU 需核实形态 + SunOS/Solaris 镜像红线」落到产包口径卡。**本任务不产包、不改目录 jsonl、只出准备卡。**

## 1. 适用账号

03 线内容账号（设备包与目录流水线）。

## 2. 前置（执行前必读，绝对路径）

- 研究卡（母本）：`D:\work\03\repo\docs\research\hall-workstation\02_SPARCstation1.md`（证据 S113–S115）
- 定案表（第 10 台 SPARCstation 1，目录 `C-WS-000005`）：`D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md`
- 同构产包口径卡先例（203-B 产物，体例对齐）：`D:\work\03\repo\docs\research\hall-personal-batch2\12_Amiga1000产包口径卡.md`
- 工作站厅已有包（形态参照）：`D:\work\03\repo\content\next\`（hall-workstation 同厅）
- 02 线分档口径：`D:\work\02\repo\docs\第二批分档验收口径_v1.md`
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（绝对路径）

1. 新增 `D:\work\03\repo\docs\research\hall-workstation\03_SPARCstation1产包口径卡.md`，含：
   - **模拟器形态**：`emulator` 字段写法（QEMU sparc「需核实」：保守 `emulator="none"` + NOTE 提示，或 `qemu`（需核实），以 schema 与 02 线口径裁决为准）；QEMU 二进制不进仓库声明；
   - **SunOS/Solaris 镜像红线**：不入库、不下载、只清单级引用（slots/media 用户自备）；
   - **产包字段清单**：meta/runtime/assemblies 6 件（whole + 主机/显示器/键盘/鼠标/外设等，以研究卡部件为准）/annotations/encyclopedia/THIRD_PARTY 逐件口径；
   - **「需核实」清单**：尺寸/参数/QEMU 许可（193-B 已标，本卡沿用并补产包侧口径）。
2. `D:\work\03\repo\docs\TASK-208-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包、不改目录 jsonl、不下载 SunOS/Solaris 镜像/二进制；只出准备卡。

## 4. 验收（必须贴日志）

1. 口径卡字节数 >1200，贴字节数。
2. 三要素自检：模拟器形态 + SunOS/Solaris 红线 + 产包字段清单齐，贴命中行。
3. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出。
4. 完成报告贴「需核实」清单与 emulator 口径裁决结果。

## 5. 红线

- 不下载 SunOS/Solaris 镜像/ROM/二进制/固件（只清单级引用，用户自备）
- 不编造史实：尺寸/参数/QEMU 许可无可靠来源一律标「需核实」
- 只改 03 线目录（`docs\research\hall-workstation\`、报告文件），不碰 01/02/05 线
- 不产包、不改目录 jsonl
- 禁低质产出：口径卡三要素齐、来源可溯；完成报告 500–600 字（不含日志块）

## 6. 积分预算

≤ 230 积分。

## 7. 完成报告路径

`D:\work\03\repo\docs\TASK-208-B_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与 emulator 口径裁决结果）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
