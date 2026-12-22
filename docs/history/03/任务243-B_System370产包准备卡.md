# 任务 243-B（03 线）：第三批首台 System/370 产包准备卡（Hercules QPL 隔离形态）

> 编号：243-B（03 线·本轮编号 243 的 B 任务，与 243-A 同批配套）
> 性质：第三批首台 IBM System/370 的**产包准备卡**（研究卡 14_IBMSystem370 已齐，Hercules QPL 隔离形态），供定案后产包领取。**本任务不产包、不改目录 jsonl、只出准备卡。**

## 1. 适用账号

03 线内容账号（设备包与目录流水线）。

## 2. 前置（执行前必读，绝对路径）

- 研究卡（母本）：`D:\work\03\repo\docs\research\hall-mainframe\14_IBMSystem370.md`（证据 S119–S120）
- 过闸预检总卡（口径母本）：`D:\work\02\repo\docs\第三批首批过闸口径预检总卡_v1.md`
- 产包顺序与口径终版（242-A 同批，若未出则跳过）：`D:\work\02\repo\docs\第三批产包顺序与口径终版_v1.md`
- 同构产包口径卡先例：`D:\work\03\repo\docs\research\hall-personal-batch2\12_Amiga1000产包口径卡.md`（GPL 隔离形态先例）
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（绝对路径）

1. 新增 `D:\work\03\repo\docs\research\hall-mainframe\16_System370产包口径卡.md`，含：
   - **模拟器形态**：`emulator="hercules"`（**QPL**，非 GPL——228-A 已核实；QPL「不得分发修改副本」条款的隔离口径：独立进程、二进制不进仓库）；若许可核实不足则降 `none`（227-B 备选）；
   - **IBM 操作系统磁盘镜像红线**：不入库、不下载、只清单级引用（slots/media 用户自备）；
   - **产包字段清单**：meta/runtime/assemblies 6 件（whole + 主机柜/控制台/磁带机/打印终端等，以研究卡部件为准）/annotations/encyclopedia/THIRD_PARTY 逐件口径；
   - **「需核实」清单**：尺寸/Hercules 支持程度/IBM 镜像合规路径（228-A 已标，本卡沿用并补产包侧口径）。
2. `D:\work\03\repo\docs\TASK-243-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包、不改目录 jsonl、不下载 IBM 系统镜像/二进制；只出准备卡。

## 4. 验收（必须贴日志）

1. 口径卡字节数 >1200，贴字节数。
2. 三要素自检：模拟器形态 + IBM 镜像红线 + 产包字段清单齐，贴命中行。
3. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 预期 49/49 或更高全 PASS、rc=0，贴输出。
4. 完成报告贴「需核实」清单与 QPL 隔离口径对齐结果。

## 5. 红线

- 不下载 IBM 操作系统镜像/ROM/二进制/固件（只清单级引用，用户自备）
- 不编造史实：尺寸/参数/Hercules 支持度无可靠来源一律标「需核实」
- 只改 03 线目录（`docs\research\hall-mainframe\`、报告文件），不碰 01/02/05 线
- 不产包、不改目录 jsonl
- 禁低质产出：口径卡三要素齐、来源可溯；完成报告 500–600 字（不含日志块）

## 6. 积分预算

≤ 230 积分。

## 7. 完成报告路径

`D:\work\03\repo\docs\TASK-243-B_完成报告.md`（贴第 4 章全部日志）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
