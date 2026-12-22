# 任务 273-A（03 线）：IBM PC XT 产包口径卡（第三批第四张）

> 编号：TASK-273-A · 所属：03 内容线（研究卡/口径卡）· 与 273-B 并列为本轮两份子任务。
> 背景：第三批产包口径卡进度 3/10：System/370（hall-mainframe 16 号）、MSX2（hall-personal-batch2 22 号）、Macintosh Plus（hall-personal-batch2 23 号）。第三批顺序（242-A）：System/370 → MSX2 → Macintosh Plus → **IBM PC XT** → ……。本任务做第三批**第四张产包口径卡：IBM PC XT**（模拟器候选 86Box，251-B 槽位预留已登记）。**只改 03 目录，纯文档口径卡，不产包、不改目录 jsonl、不 allocate id。**

## 1. 适用账号

03 执行账号（内容/研究）。只改 `D:\work\03\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\03\repo\docs\research\hall-personal-batch2\14_IBMPCXT.md` —— IBM PC XT 第三批研究卡（史实/证据母本）。
2. `D:\work\03\repo\docs\research\hall-personal-batch2\23_MacintoshPlus产包口径卡.md` —— 第三批口径卡最新先例（六节体例母本）。
3. `D:\work\03\repo\docs\research\hall-personal-batch2\12_Amiga1000产包口径卡.md` —— 家用机完整包体例参照（含 ROM 红线口径）。
4. `D:\work\02\repo\docs\第三批产包验收清单_v1.md` —— 252-B 产物（产包验收口径，只读）。
5. `D:\work\03\repo\docs\research\hall-personal-batch2\05_证据包索引.md` —— 证据编号登记口径（本卡不新增证据）。

## 3. 交付物（路径列表）

- [ ] `D:\work\03\repo\docs\research\hall-personal-batch2\24_IBMPCXT产包口径卡.md`（≥2500 字节，按 23 号六节体例）：①模拟器形态（86Box 候选，许可/成熟度标 [需核实]，无合规路径则 emulator="none" 保守降级）；②IBM PC 系统 ROM/BIOS/磁盘镜像红线（只清单级引用，不入库不下载）；③产包字段清单（meta/runtime/assemblies/annotations/encyclopedia/THIRD_PARTY 逐项，manufacturer=IBM、era 按研究卡口径、sinks 按整机形态口径）；④「需核实」清单；⑤目录反链口径；⑥产包体例对齐说明。
- [ ] **静态验收**：不碰 jsonl、不产包。
- [ ] `D:\work\03\repo\docs\TASK-273-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包、不改目录 jsonl、不 allocate id；不改 01/02/04/05 线；产包待第三批定案（用户点头）后另行排轮。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\03\repo`：

1. 门禁只读复测（预期 54/54 或更高全 PASS、rc=0）：
   ```
   py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
2. 口径卡自证：贴字节数（>2500）+ 六节标题命中 + 「需核实」清单条数。
3. 改动清单自证：本任务只新增 1 份 md + 完成报告，贴改动文件清单。

## 5. 红线

- **不产包、不改 jsonl、不 allocate**；纯文档口径卡。
- **不下载 / 不启动**任何二进制、模拟器进程；IBM PC ROM/BIOS/磁盘镜像红线只清单级引用。
- **不臆造**：史实/参数以 14 号研究卡为准，无源标「需核实」。
- **只改 03 目录**；不改 01/02/04/05 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 240 积分。

## 7. 完成报告路径

写至 `D:\work\03\repo\docs\TASK-273-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、五份前置文件绝对路径、交付物条目与「本任务不做」边界、三条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若前置文件路径与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
