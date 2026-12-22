# 任务 198-B（03 线）：第二批第 8 台 Apple IIe 单独研究卡（产包备料）

> 编号：198-B（03 线·本轮编号 198 的 B 任务，与 198-A 同批配套）
> 性质：第二批第 8 台 Apple IIe 的研究卡（产包前备料）。现有 `hall-personal-batch2\03_AppleII系谱.md` 是「系谱卡」非「单独 Apple IIe 卡」，本任务补一份**单独 Apple IIe 研究卡**，供后续产包取用。目录 id 仍为占位 `C-PC-0000xx`（待 02 线 id_registry allocate），本任务只做研究卡、不产包、不改目录 jsonl、不 allocate id。

## 1. 适用账号

03 线内容账号（设备包与目录流水线）。

## 2. 前置（执行前必读，绝对路径）

- 系谱卡（Apple II 系谱母本，史实来源）：`D:\work\03\repo\docs\research\hall-personal-batch2\03_AppleII系谱.md`
- 定案表（第 8 台 Apple IIe，目录占位 `C-PC-0000xx`）：`D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md`
- 同构研究卡体例（个人机 batch2）：`D:\work\03\repo\docs\research\hall-personal-batch2\10_Amiga1000.md`、`D:\work\03\repo\docs\research\hall-personal-batch2\09_Altair8800.md`
- 证据包索引（续编号）：`D:\work\03\repo\docs\research\hall-personal-batch2\05_证据包索引.md`
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（绝对路径）

1. 新增 `D:\work\03\repo\docs\research\hall-personal-batch2\11_AppleIIe.md`，含：
   - 史实节（Apple IIe 1983 年发布、Apple II 长寿产品线中坚，来源标证据 S 续排）；
   - 尺寸依据（标「需核实」）；
   - 部件分解草图清单（整机 + 键盘/主板/电源/显示器/软驱等低模部件）；
   - L1-L3 拆解要点；
   - 模拟器行：**MAME 驱动（需核实），Kickstart/ROM 红线**（Apple IIe ROM 不入库，只清单级引用）；
   - 出处清单 + 目录 id 占位说明（`C-PC-0000xx` 待 02 线 allocate）。
2. 证据包索引回填：`D:\work\03\repo\docs\research\hall-personal-batch2\05_证据包索引.md` 追加 Apple IIe 证据 S 编号。
3. `D:\work\03\repo\docs\TASK-198-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包、不改目录 jsonl、不 allocate id、不改 01/02/05 线文件。

## 4. 验收（必须贴日志）

1. 研究卡字节数自检：`11_AppleIIe.md` >1200 字节，贴字节数。
2. 五要素自检：史实/尺寸/部件草图/模拟器行/出处清单齐，贴命中行。
3. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出。
4. 完成报告贴「需核实」清单与目录 id 占位说明。

## 5. 红线

- 不下载 ROM/磁盘镜像/二进制/固件（Apple IIe ROM 红线，只清单级引用）
- 不编造史实：尺寸/主频/内存/销量/许可无可靠来源一律标「需核实」
- 只改 03 线目录（`docs\research\hall-personal-batch2\`、报告文件），不碰 01/02/05 线
- 不产包、不改目录 jsonl、不 allocate id（占位 `C-PC-0000xx` 如实登记）
- 禁低质产出：五要素齐、来源可溯；完成报告 500–600 字（不含日志块）

## 6. 积分预算

≤ 230 积分。

## 7. 完成报告路径

`D:\work\03\repo\docs\TASK-198-B_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与 id 占位说明）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
