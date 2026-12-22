# 任务 240-B（05 线）：PlayStation 产包准备卡（21 号，低模已齐）

> 编号：240-B（05 线·本轮编号 240 的 B 任务，与 240-A 同批配套）
> 性质：**轻量产包准备卡**——235-B 已完成 PlayStation 低模样板（6 件 gltf）。本任务产出**PlayStation 产包准备卡**（21 号）：产包字段清单 + id/目录条目方案 + PS1 BIOS 红线 + 模拟器候选口径，供后续完整产包备料。**本任务不做产包/目录改动，纯准备卡。**

## 1. 适用账号

05 线执行账号（AppleII/游戏机线，家电外设 + 游戏机 + 手持谱系）。

## 2. 前置（执行前必读，绝对路径）

- 低模预研卡（20 号，母本）：`D:\work\05\repo\docs\research\console-batch1\20_PlayStation低模样板预研卡.md`
- PlayStation 研究卡（模拟器/史实）：`D:\work\05\repo\docs\research\console-batch2\15_PlayStation研究卡.md`
- 低模样板（已齐 6 件）：`D:\work\05\repo\content\playstation\assemblies\`（235-B 产物）
- 完整包先例（产包字段清单参照）：`D:\work\05\repo\content\apple-iie\`（210-A 产物）
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（路径）

1. 新增 `D:\work\05\repo\docs\research\console-batch1\21_PlayStation产包准备卡.md`，含：
   - **产包字段清单**：meta（id 建议 `playstation`、era=1994、category=console、manufacturer=Sony）/runtime（emulator 候选：ePSXe/PCSX 等标 [需核实]，无 bone 时保守 `none`）/annotations/encyclopedia/THIRD_PARTY 逐件口径；
   - **id/目录条目方案**：目录条目待 02 线 allocate 或游戏机目录既有条目核对（以实际为准，不臆造）；
   - **PS1 BIOS 红线**：不入库、不下载、只清单级引用；
   - **「需核实」清单**：尺寸/配色/模拟器候选许可。
2. `D:\work\05\repo\docs\TASK-240-B_完成报告.md`（见第 7 章）。
3. 本卡**不新增/不修改**任何 gltf、meta.json、annotations、目录 jsonl。

## 4. 验收（可执行核对清单，贴日志）

1. 准备卡文件存在且 >800 字节，贴字节数。
2. 产包字段清单 + id 方案 + BIOS 红线三要素齐，贴命中行。
3. 「需核实」已标注，无编造史实断言。
4. 本任务只新增 21 号准备卡 + 完成报告两个文件，无其它文件改动。
5. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 预期 49/49 或更高全 PASS、rc=0，贴输出。
6. 完成报告 500–600 字，贴上述 1–5 项自查结果。

## 5. 红线

- 不下载 ROM/BIOS/二进制/贴图资源（纯准备卡；PS1 BIOS 红线只清单级引用）
- 不编造史实：参数/许可无来源一律标「需核实」
- 只改 05 目录：仅新增 `console-batch1\21_PlayStation产包准备卡.md` 与 `docs\TASK-240-B_完成报告.md` 两个文件
- **不做 gltf、不动 meta.json / annotations / 目录 jsonl**：本任务是准备，产包在后续轮次
- 禁低质产出：三要素齐、来源可查

## 6. 积分预算

≤ 230 积分（轻量线，不得超出）。

## 7. 完成报告路径

`D:\work\05\repo\docs\TASK-240-B_完成报告.md`（正文 500–600 字，贴第 4 章核对清单结果）。

## 8. 自包含说明

接棒账号只读本文档即可执行；本任务产出仅两份 md（21 号准备卡 + 完成报告），不含 git 操作，推送由统筹统一收口。
