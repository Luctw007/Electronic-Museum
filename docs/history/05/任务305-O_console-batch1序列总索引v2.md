# 任务 305-O（05 线）：console-batch1 序列总索引 v2（35 号升级）

> 编号：TASK-305-O · 所属：05 游戏机线 · 与本轮 A~T 共 20 份子任务并列。
> 背景：35 号 console-batch1 序列总索引 v1 覆盖 00-34 号。本轮 GameCube/Xbox/Xbox360/Wii/PS3/Switch 预研·准备卡新增（38-44 号）。本任务做 **35 号序列总索引 v2**：00-44 号逐号索引 + 第六代/第七代主机归属补登 + 检索指引更新。**只改 05 目录，纯文档索引，不产包、不改 jsonl。**

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\35_console-batch1序列总索引_v1.md` —— 295-E 产物（索引母本，待升级）。
2. `D:\work\05\repo\docs\research\console-batch1\38_GameCube产包准备卡.md` —— 305-B 产物。
3. `D:\work\05\repo\docs\research\console-batch1\39_Xbox低模样板预研卡.md` —— 305-D 产物。
4. `D:\work\05\repo\docs\research\console-batch1\40_Xbox产包准备卡.md` —— 305-F 产物。
5. `D:\work\05\repo\docs\research\console-batch1\41_Xbox360低模样板预研卡.md` —— 305-H 产物。
6. `D:\work\05\repo\docs\research\console-batch1\42_Wii低模样板预研卡.md` —— 305-I 产物。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\docs\research\console-batch1\35_console-batch1序列总索引_v2.md`（≥2500 字节）：①00-44 号逐号索引表（新增 38 GameCube 准备/39 Xbox 预研/40 Xbox 准备/41 Xbox360 预研/42 Wii 预研/43 PS3 预研/44 Switch 预研）；②第六代（Xbox/GameCube）与第七代（Xbox360/Wii/PS3）主机归属补登；③console-batch2 交叉引用更新；④检索指引更新（第六/七代主机按号定位）。
- [ ] **静态验收**：逐号全覆盖 + 不产包、不改 jsonl。
- [ ] `D:\work\05\repo\docs\TASK-305-O_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包、不改 jsonl；不下载 ROM/BIOS/贴图；不改 01/02/03/04 线；不改 35 号 v1 原文（另存 v2）。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁只读复测（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 索引自证：贴字节数（>2500）+ 00-44 号逐号命中（45 行）+ 六/七代主机归属命中。
3. 改动清单自证：本任务只新增 35 号 v2 + 完成报告（不改 v1）。

## 5. 红线

- **不产包、不改 jsonl**；纯索引，另存 v2 不改 v1 原文。
- **不下载 ROM/BIOS/二进制/贴图**。
- **不臆造**：索引以 design/research 目录实测清单为准。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 230 积分（轻量线）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-305-O_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、三条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 35 号 v1 索引口径与本文不一致，以 v1 为准，并在完成报告「漂移」节回写。
