# 任务 265-A（05 线）：Sega Saturn 完整产包（按 25 号准备卡）

> 编号：TASK-265-A · 所属：05 游戏机线 · 与 265-B 并列为本轮两份子任务。
> 背景：Sega Saturn 低模样板 6 件 gltf 已齐（260-A，>100 且 <4000 顶点，节点名=node_id，纯色无贴图）；产包准备卡 25 号已出（260-B：字段清单 + 目录条目方案 + BIOS 红线 + 需核实清单）。本任务按 25 号准备卡执行 **Saturn 完整产包**：meta/annotations/encyclopedia/THIRD_PARTY + 目录回填 G-HC-000055，过闸验收。**只改 05 目录；产包轮次豁免。**
> 最接近先例：playstation（255-A，同属第五代光盘主机）。

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\25_SegaSaturn产包准备卡.md` —— 260-B 产物（字段清单/目录方案/红线，产包母本）。
2. `D:\work\05\repo\docs\research\console-batch1\24_SegaSaturn低模样板预研卡.md` —— 低模口径（尺寸/配色/识别件）。
3. `D:\work\05\repo\content\sega-saturn\assemblies\` —— 260-A 低模 6 件 gltf + MESHES.md（cd_drive 标注「可开合识别件」）。
4. `D:\work\05\repo\content\playstation\` —— 完整包先例（meta.json/annotations/encyclopedia/THIRD_PARTY 体例）。
5. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— 目录条目 G-HC-000055（产包时回填）。
6. `D:\work\05\repo\docs\research\console-batch2\18_第二批主机研究卡.md` —— Saturn 史实底本（encyclopedia 取材）。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\content\sega-saturn\meta.json`：id=sega-saturn / era=1994 / category=game-console / manufacturer=Sega / runtime.emulator="none"（BIOS 红线保守）/ media_hint=cd_rom / bios_required=false / output_sinks=crt_display+speaker / input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`，对齐 playstation 先例）。
- [ ] `D:\work\05\repo\content\sega-saturn\annotations\`：≥30 条（16 role + 12 flow + 2 anim，开盖放碟动画用 anim 承载；cd_drive 开合识别件）。
- [ ] `D:\work\05\repo\content\sega-saturn\encyclopedia\`：≥2500 汉字（底本=18 号研究卡史实节：双 SH-2 CPU、世嘉由盛转衰；无源标 [需核实]）。
- [ ] `D:\work\05\repo\content\sega-saturn\THIRD_PARTY.md`：行三件套（分档+URL+日期）+ BIOS/ROM 红线声明（只清单级引用）。
- [ ] **目录回填**：`游戏机与手持大类_目录_v2.jsonl` 中 G-HC-000055「Sega Saturn」status planned→done、device_id→sega-saturn（不新建条目）。
- [ ] `D:\work\05\repo\docs\TASK-265-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不下载 ROM/BIOS/二进制/贴图；不新增/修改 gltf（低模 260-A 已定）；不动家电影音目录；不改 01/02/03/04 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁全量复测（预期 54/54 或更高全 PASS、rc=0；产包后 sega-saturn 入闸，级别上升为实测值）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 逐包 validate + model_check（对 content\sega-saturn 单独跑）：FAIL 0 / WARN 0，贴输出。
3. 反链自证：catalog_ref 中 G-HC-000055→sega-saturn 反链 done，REF-02 缺失 0。
4. 红线自证：本任务未新增 gltf；BIOS/ROM 只清单级引用；改动文件清单（仅 meta/annotations/encyclopedia/THIRD_PARTY/目录 jsonl/完成报告）。

## 5. 红线

- **不下载 ROM/BIOS/二进制/贴图**；Saturn BIOS/ROM 红线只清单级引用（emulator 保守 none）。
- **不臆造**：尺寸/配色/参数沿用 24/18 号卡并标 [需核实]。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 400 积分（产包轮次豁免）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-265-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 25 号准备卡字段与本文描述不一致，以准备卡为准，并在完成报告「漂移」节回写。
