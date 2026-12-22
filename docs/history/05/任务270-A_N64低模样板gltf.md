# 任务 270-A（05 线）：Nintendo 64 低模样板 gltf（按 26 号预研卡）

> 编号：TASK-270-A · 所属：05 游戏机线 · 与 270-B 并列为本轮两份子任务。
> 背景：N64 低模样板预研卡 26 号已出（265-B，7648 字节：8 件拆分方案 + 尺寸证据表 + 配色表 + 识别件/动画候选 + BIOS 红线）。游戏机线回归建模序列：PlayStation 产包收官 → Saturn 低模+产包收官（260-A/265-A）→ 本任务做 **N64 低模样板 gltf**（第三台回归建模，类比 260-A Saturn 低模体例）。**只改 05 目录；轻量线。**

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\26_N64低模样板预研卡.md` —— 265-B 产物（8 件拆分/尺寸/配色母本）。
2. `D:\work\05\repo\content\sega-saturn\assemblies\` —— 260-A Saturn 低模 6 件 gltf + MESHES.md（低模体例母本：节点名=node_id、纯色无贴图、>100 且 <4000 顶点）。
3. `D:\work\05\repo\docs\research\console-batch1\24_SegaSaturn低模样板预研卡.md` —— 预研→低模落地对照参照。
4. `D:\work\05\repo\content\playstation\` —— 产包先例（低模与产包件对照，只读）。
5. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— G-HC-000062「Nintendo 64」条目（只读，本任务不回填）。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\content\nintendo-64\assemblies\` 下按 26 号拆分方案建 8 件低模 gltf（chassis / cartridge_slot / cartridge / mainboard / power_supply / controller_port / expansion_slot / controller）+ `MESHES.md`：节点名 = node_id、baseColorFactor 纯色无贴图（全 0–1，配色按 26 号配色表）、每件顶点 >100 且 <4000；识别件（cartridge/cartridge_slot 插拔、controller 模拟摇杆）在 MESHES.md 标注。
- [ ] **静态验收**：逐件 POSITION accessor count 核对 + baseColorFactor 核对 + gltf JSON 解析 + base64 解码字节数 == byteLength。
- [ ] `D:\work\05\repo\docs\TASK-270-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：**未建** meta.json / annotations / 目录 jsonl（低模样板待产包轮次入链，对齐 260-A 口径）；不下载 ROM/BIOS/贴图；不改 01/02/03/04 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁只读复测（预期 54/54 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 顶点数自检：8 件逐件贴 POSITION accessor count（均 >100 且 <4000）。
3. baseColorFactor 自检：每件 ≥1 条且数值 0–1，贴配色摘录。
4. 改动清单自证：本任务只新增 nintendo-64\assemblies\ 8 件 gltf + MESHES.md + 完成报告。

## 5. 红线

- **不下载 ROM/BIOS/二进制/贴图**；N64 BIOS/ROM 红线只清单级引用。
- **不臆造**：尺寸/配色沿用 26 号预研卡，无源处标 [需核实]。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 230 积分（轻量线）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-270-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、五份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 26 号预研卡拆分方案与本文描述不一致，以 26 号为准，并在完成报告「漂移」节回写。
