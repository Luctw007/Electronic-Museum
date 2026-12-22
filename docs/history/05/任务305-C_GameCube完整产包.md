# 任务 305-C（05 线）：Nintendo GameCube 完整产包（按 38 号准备卡）

> 编号：TASK-305-C · 所属：05 游戏机线 · 与本轮 A~T 共 20 份子任务并列。
> 背景：GameCube 低模 8 件 gltf 已齐（305-A）+ 38 号产包准备卡已出（305-B）。本任务按 38 号准备卡执行 **GameCube 完整产包**：meta/annotations/encyclopedia/THIRD_PARTY + 目录回填 G-HC-000066，过闸验收。**只改 05 目录；产包轮次豁免。**

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\38_GameCube产包准备卡.md` —— 305-B 产物（产包母本）。
2. `D:\work\05\repo\docs\research\console-batch1\32_GameCube低模样板预研卡.md` —— 尺寸/配色/识别件。
3. `D:\work\05\repo\content\gamecube\assemblies\` —— 305-A 低模 8 件 gltf + MESHES.md。
4. `D:\work\05\repo\content\playstation-2\` —— 完整包先例（体例）。
5. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— G-HC-000066（产包时回填）。
6. `D:\work\05\repo\docs\research\console-batch2\18_第二批主机研究卡.md` —— 史实底本。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\content\gamecube\meta.json`：id=gamecube / era=2001 / category=game-console / manufacturer=Nintendo / emulator="none"（BIOS 红线保守）/ media_hint=cd_rom（miniDVD 无枚举降级标注）/ output_sinks=crt_display+speaker / input_map 8 动作（`^KEY_[A-Z0-9_]+$`）。
- [ ] `annotations\`：≥30 条（16 role + 12 flow + 2 anim，提手/手柄识别件）；`encyclopedia\`：≥2500 汉字（无源标 [需核实]）；`THIRD_PARTY.md`：三件套 + GameCube BIOS/ROM 红线。
- [ ] **目录回填**：G-HC-000066 status planned→done、device_id→gamecube（不新建条目）。
- [ ] `D:\work\05\repo\docs\TASK-305-C_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不下载 ROM/BIOS/二进制/贴图；不新增/修改 gltf（低模 305-A 已定）；不改 01/02/03/04 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁全量复测（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 逐包 validate + model_check（对 content\gamecube 单独跑）：FAIL 0 / WARN 0，贴输出。
3. 反链自证：catalog_ref 中 G-HC-000066→gamecube done，REF-02 缺失 0。
4. 红线自证：本任务未新增 gltf；改动文件清单（仅 meta/annotations/encyclopedia/THIRD_PARTY/目录 jsonl/完成报告）。

## 5. 红线

- **不下载 ROM/BIOS/二进制/贴图**；GameCube BIOS/ROM 红线只清单级引用（emulator 保守 none）。
- **不臆造**：参数沿用 32 号预研卡并标 [需核实]。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 400 积分（产包轮次豁免）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-305-C_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 38 号准备卡字段与本文描述不一致，以准备卡为准，并在完成报告「漂移」节回写。
