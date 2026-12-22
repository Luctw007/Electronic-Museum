# 任务 280-B（05 线）：Sega Dreamcast 产包准备卡（29 号）

> 编号：TASK-280-B · 所属：05 游戏机线 · 与 280-A 并列为本轮两份子任务。
> 背景：Dreamcast 低模样板 gltf 由 280-A 同轮执行（8 件低模）；本任务做 **29 号 Dreamcast 产包准备卡**（类比 27 号 N64 产包准备卡体例），为下一轮 Dreamcast 完整产包备料。**只改 05 目录，纯准备卡，不产包、不改 jsonl、不建模。**

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\28_Dreamcast低模样板预研卡.md` —— 275-B 产物（Dreamcast 证据/参数母本）。
2. `D:\work\05\repo\docs\research\console-batch1\27_N64产包准备卡.md` —— 270-B 产物（准备卡体例母本：字段清单/目录方案/BIOS 红线/需核实）。
3. `D:\work\05\repo\content\nintendo-64\meta.json` + `runtime.json` —— 275-A 产包先例（字段实填参照）。
4. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— G-HC-000064「Sega Dreamcast」（era 1998，只读）。
5. `D:\work\05\repo\docs\research\console-batch2\18_第二批主机研究卡.md` —— 主机史实底本（Dreamcast 若在册则取，不在册标需核实）。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\docs\research\console-batch1\29_Dreamcast产包准备卡.md`（≥2500 字节，按 27 号体例）：①产包字段清单（meta：id=sega-dreamcast / era=1998 / category=game-console / manufacturer=Sega；runtime：emulator 保守 none、media_hint=gd_rom（GD-ROM 介质，若 27 号体例无此枚举则按先例最接近值并标注）、output_sinks、input_map 8 动作；annotations ≥30 条含光盘盖开合/VMU 识别件；encyclopedia ≥2500 汉字；THIRD_PARTY 三件套+红线）；②目录条目方案（G-HC-000064 产包时回填 status→done、device_id→sega-dreamcast，无需新建条目）；③Dreamcast BIOS/ROM 红线（只清单级引用）；④「需核实」清单（尺寸/配色/参数/模拟器候选逐条可溯 28 号预研卡）。
- [ ] **静态验收**：本卡纯准备，不新增/修改任何 gltf、meta.json、annotations、目录 jsonl。
- [ ] `D:\work\05\repo\docs\TASK-280-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包、不改目录 jsonl、不建模；不改 01/02/03/04 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁只读复测（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 准备卡自证：贴字节数（>2500）+ 四节标题命中（字段清单/目录方案/BIOS 红线/需核实）+ 「需核实」条数。
3. 改动清单自证：本任务只新增 1 份 md + 完成报告，贴改动文件清单。

## 5. 红线

- **不产包、不改 jsonl、不建模**；纯文档准备卡。
- **不下载 ROM/BIOS/二进制/贴图**；Dreamcast BIOS/ROM 红线只清单级引用。
- **不臆造**：尺寸/配色/参数无来源一律标 [需核实]。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 230 积分（轻量线）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-280-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、五份前置文件绝对路径、交付物条目与「本任务不做」边界、三条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 27 号准备卡体例与本文描述不一致，以 27 号为准，并在完成报告「漂移」节回写。
