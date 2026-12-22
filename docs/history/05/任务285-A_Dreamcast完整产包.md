# 任务 285-A（05 线）：Sega Dreamcast 完整产包（按 29 号准备卡）

> 编号：TASK-285-A · 所属：05 游戏机线 · 与 285-B 并列为本轮两份子任务。
> 背景：Dreamcast 低模样板 8 件 gltf 已齐（280-A，节点名=node_id，纯色无贴图，>100 且 <4000 顶点）；产包准备卡 29 号已出（280-B：字段清单 + 目录条目方案 + BIOS 红线 + 需核实清单，media_hint=cd_rom 为 GD-ROM 无枚举的降级标注）。本任务按 29 号准备卡执行 **Dreamcast 完整产包**：meta/annotations/encyclopedia/THIRD_PARTY + 目录回填 G-HC-000064，过闸验收。**只改 05 目录；产包轮次豁免。**
> 最接近先例：nintendo-64（275-A，同序列前一台）。

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\29_Dreamcast产包准备卡.md` —— 280-B 产物（字段清单/目录方案/红线，产包母本）。
2. `D:\work\05\repo\docs\research\console-batch1\28_Dreamcast低模样板预研卡.md` —— 275-B 产物（尺寸/配色/识别件口径）。
3. `D:\work\05\repo\content\sega-dreamcast\assemblies\` —— 280-A 低模 8 件 gltf + MESHES.md（gd_drive 光盘盖开合、vmu 含小屏幕识别件）。
4. `D:\work\05\repo\content\nintendo-64\` —— 完整包先例（meta.json/runtime.json/annotations/encyclopedia/THIRD_PARTY 体例）。
5. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— 目录条目 G-HC-000064（产包时回填）。
6. `D:\work\05\repo\docs\research\console-batch2\18_第二批主机研究卡.md` —— Dreamcast 史实底本（encyclopedia 取材，无源标需核实）。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\content\sega-dreamcast\meta.json`：id=sega-dreamcast / era=1998 / category=game-console / manufacturer=Sega / runtime.emulator="none"（BIOS 红线保守）/ media_hint=cd_rom（GD-ROM 无枚举降级，标注保留）/ output_sinks=crt_display+speaker / input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`，对齐 29 号准备卡）。
- [ ] `D:\work\05\repo\content\sega-dreamcast\annotations\`：≥30 条（16 role + 12 flow + 2 anim，光盘盖开合/VMU 识别件用 anim 承载）。
- [ ] `D:\work\05\repo\content\sega-dreamcast\encyclopedia\`：≥2500 汉字（底本=18 号研究卡 Dreamcast 史实节；无源标 [需核实]）。
- [ ] `D:\work\05\repo\content\sega-dreamcast\THIRD_PARTY.md`：行三件套（分档+URL+日期）+ Dreamcast BIOS/ROM 红线声明（只清单级引用）。
- [ ] **目录回填**：`游戏机与手持大类_目录_v2.jsonl` 中 G-HC-000064「Sega Dreamcast」status planned→done、device_id→sega-dreamcast（不新建条目）。
- [ ] `D:\work\05\repo\docs\TASK-285-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不下载 ROM/BIOS/二进制/贴图；不新增/修改 gltf（低模 280-A 已定）；不改 01/02/03/04 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁全量复测（预期 55/55 或更高全 PASS、rc=0；镜像同步前共享盘视图以实测为准）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 逐包 validate + model_check（对 content\sega-dreamcast 单独跑）：FAIL 0 / WARN 0，贴输出。
3. 反链自证：catalog_ref 中 G-HC-000064→sega-dreamcast 反链 done，REF-02 缺失 0。
4. 红线自证：本任务未新增 gltf；Dreamcast BIOS/ROM 只清单级引用；改动文件清单（仅 meta/annotations/encyclopedia/THIRD_PARTY/目录 jsonl/完成报告）。

## 5. 红线

- **不下载 ROM/BIOS/二进制/贴图**；Dreamcast BIOS/ROM 红线只清单级引用（emulator 保守 none）。
- **不臆造**：尺寸/配色/参数沿用 28 号预研卡并标 [需核实]。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 400 积分（产包轮次豁免）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-285-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 29 号准备卡字段与本文描述不一致，以准备卡为准，并在完成报告「漂移」节回写。
