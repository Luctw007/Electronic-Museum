# 任务 305-R（05 线）：家用机目录 planned 核对（第六/七代主机条目巡检）

> 编号：TASK-305-R · 所属：05 游戏机线 · 与本轮 A~T 共 20 份子任务并列。
> 背景：34 号游戏机目录 planned 核对已出（295-D），本轮 GameCube/Xbox 产包回填目录（305-C/G）。本任务做 **家用机目录 planned 核对 v2**：第六/七代主机条目（GameCube/Xbox/Xbox360/Wii/PS3/Switch 等）状态巡检 + done 回填核对。**只改 05 目录，纯巡检，不回填、不改 jsonl。**

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\34_游戏机目录planned核对_v1.md` —— 295-D 产物（核对母本，待升 v2）。
2. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— 目录母本（只读，核对对象）。
3. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.md` —— 目录人读版（核对参照）。
4. `D:\work\05\repo\content\gamecube\meta.json` —— 305-C 产物（GameCube done 核对）。
5. `D:\work\05\repo\content\xbox\meta.json` —— 305-G 产物（Xbox done 核对）。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\docs\research\console-batch1\34_游戏机目录planned核对_v2.md`（≥2500 字节）：①第六/七代主机条目状态表（GameCube/Xbox done 回填核对 + Xbox360/Wii/PS3/Switch planned 待产包）；②G-AC/G-HH 前缀总数核对（planned/done 计数）；③与 295-J 街机巡检交叉引用；④回填清单（done 条目 device_id 对照）。
- [ ] **静态验收**：六/七代主机逐台在列 + 不回填、不改 jsonl。
- [ ] `D:\work\05\repo\docs\TASK-305-R_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不回填、不改 jsonl；不下载 ROM/BIOS/贴图；不改 01/02/03/04 线；不改 34 号 v1 原文（另存 v2）。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁只读复测（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 核对卡自证：贴字节数（>2500）+ 六/七代主机逐台命中 + done 回填核对命中。
3. 改动清单自证：本任务只新增 34 号 v2 + 完成报告（不改 v1、不改 jsonl）。

## 5. 红线

- **不回填、不改 jsonl**；纯巡检，另存 v2 不改 v1。
- **不下载 ROM/BIOS/二进制/贴图**。
- **不臆造**：目录状态实测（读 jsonl + meta.json）。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 230 积分（轻量线）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-305-R_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、五份前置文件绝对路径、交付物条目与「本任务不做」边界、三条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 34 号 v1 核对口径与本文不一致，以 v1 为准，并在完成报告「漂移」节回写。
