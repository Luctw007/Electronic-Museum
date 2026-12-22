# 任务 305-A（05 线）：Nintendo GameCube 低模样板 gltf 制作（按 32 号预研卡）

> 编号：TASK-305-A · 所属：05 游戏机线 · 与本轮 A~T 共 20 份子任务并列。
> 背景：32 号 GameCube 低模样板预研卡已出（300-B，8 件部件分解已定）。本任务按 32 号预研卡制作 **GameCube 低模样板 gltf**（纯色无贴图、顶点预算 100-4000，类比 30 号 PS2 → 290-A 低模流程）。**只改 05 目录，产包前建模中间产物。**

## 1. 适用账号

05 执行账号（游戏机线）。只改 `D:\work\05\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\05\repo\docs\research\console-batch1\32_GameCube低模样板预研卡.md` —— 300-B 产物（部件分解/尺寸/配色/识别件母本）。
2. `D:\work\05\repo\content\playstation-2\assemblies\MESHES.md` —— 低模 gltf 体例先例（node_id 命名/纯色无贴图口径）。
3. `D:\work\05\repo\docs\research\console-batch1\30_PS2低模样板预研卡.md` —— 低模规格参照。
4. `D:\work\05\repo\docs\research\console-batch2\18_第二批主机研究卡.md` —— GameCube 史实底本（参数标 [需核实]）。
5. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— G-HC-000066 条目（只读，不新建）。

## 3. 交付物（路径列表）

- [ ] `D:\work\05\repo\content\gamecube\assemblies\`：8 件 gltf（主机方块机身 + miniDVD 光驱 + 提手 + 面板 + 底部扩展槽 + GameCube 手柄 + 光驱盖 + 卡槽盖，节点名 = node_id，纯色无贴图，顶点 100-4000）。
- [ ] `MESHES.md`：8 件件名清单 + node_id 对照 + 识别件标注（提手、手柄）。
- [ ] `D:\work\05\repo\docs\TASK-305-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不产包（meta/annotations/encyclopedia/THIRD_PARTY 留后续）、不改目录 jsonl；不下载 ROM/BIOS/贴图；不改 01/02/03/04 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：

1. 门禁只读复测（预期 55/55 或更高全 PASS、rc=0）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. 低模自证：贴 `assemblies\` 件数（8 件）+ MESHES.md 命中 + 顶点数区间（100-4000）。
3. 改动清单自证：本任务只新增 gamecube\assemblies\ 8 件 + MESHES.md + 完成报告。

## 5. 红线

- **不产包、不改 jsonl**；低模纯色无贴图、节点名 = node_id。
- **不下载 ROM/BIOS/二进制/贴图**；GameCube BIOS/ROM 红线只清单级引用。
- **不臆造**：尺寸/配色沿用 32 号预研卡并标 [需核实]。
- **只改 05 目录**；不改 01/02/03/04 线。
- **禁低质产出**：完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 230 积分（轻量线）。

## 7. 完成报告路径

写至 `D:\work\05\repo\docs\TASK-305-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、五份前置文件绝对路径、交付物条目与「本任务不做」边界、三条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 32 号预研卡部件分解与本文不一致，以 32 号为准，并在完成报告「漂移」节回写。
