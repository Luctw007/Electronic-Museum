# 任务 305-B（05 线）：GameCube 产包准备卡（console-batch1 38 号）

> 编号：TASK-305-B · 所属：05 游戏机线 · 与本轮 A~T 共 20 份子任务并列。
> 背景：GameCube 低模样板已出（305-A，8 件 gltf）。本任务出 **38 号 GameCube 产包准备卡**（类比 31 号 PS2 产包准备卡体例：字段清单 + 目录条目方案 G-HC-000066 + BIOS 红线 + media_hint 降级标注）。**只改 05 目录，纯文档准备卡，不产包、不建模。**

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\31_PS2产包准备卡.md` —— 290-B 产物（准备卡最新体例母本）。
2. `D:\work\05\repo\docs\research\console-batch1\32_GameCube低模样板预研卡.md` —— 尺寸/配色/识别件母本。
3. `D:\work\05\repo\content\gamecube\assemblies\` —— 305-A 低模 8 件 + MESHES.md。
4. `D:\work\05\repo\docs\research\console-batch2\18_第二批主机研究卡.md` —— GameCube 史实底本。
5. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— G-HC-000066 条目（只读）。
6. `D:\work\05\repo\docs\research\emu-eco\游戏机线BIOS_ROM红线口径汇总_v1.md` —— 红线口径母本。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\docs\research\console-batch1\38_GameCube产包准备卡.md`（≥2500 字节）：①meta/runtime 字段清单（id=gamecube / era=2001 / category=game-console / manufacturer=Nintendo / emulator=none 保守 / media_hint=mini_dvd 无枚举则降级 cd_rom 并标注）；②annotations 拆分方案（≥30 条：提手识别件 + 手柄识别件 + 光驱盖开合 anim）；③encyclopedia 要点；④THIRD_PARTY 三件套 + GameCube BIOS/ROM 红线；⑤目录回填方案 G-HC-000066（planned→done 预告，不新建）。
- [ ] **静态验收**：五要素齐 + 不产包、不建模、不碰 jsonl。
- [ ] `D:\work\05\repo\docs\TASK-305-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包、不改目录 jsonl；不下载 ROM/BIOS/贴图；不改 01/02/03/04 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁只读复测（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 准备卡自证：贴字节数（>2500）+ 五节标题命中 + 「需核实」条数。
3. 改动清单自证：本任务只新增 1 份 md + 完成报告。

## 5. 红线

- **不产包、不改 jsonl、不建模**；纯文档准备卡。
- **不下载 ROM/BIOS/二进制/贴图**；GameCube BIOS/ROM 红线只清单级引用（emulator 保守 none）。
- **不臆造**：尺寸/配色/参数沿用 32 号预研卡并标 [需核实]。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 230 积分（轻量线）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-305-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、三条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 31 号准备卡字段与本文不一致，以 31 号为准，并在完成报告「漂移」节回写。
