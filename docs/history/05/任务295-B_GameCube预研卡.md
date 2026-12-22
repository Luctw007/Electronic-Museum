# 任务 295-B（05 线）：Nintendo GameCube 低模样板预研卡（32 号）

> 编号：TASK-295-B · 所属：05 游戏机线 · 本轮 05 线共 13 个子任务（积分合计 1300 workbuddy）。
> 背景：游戏机线回归建模序列：PS → Saturn → N64 → Dreamcast → PS2（295-A 产包同轮）。第六代主机候选续：**Nintendo GameCube**（2001，与 PS2 同代）。本任务做 **32 号 GameCube 低模样板预研卡**（类比 30 号 PS2 预研卡体例）。**只改 05 目录，纯文档预研卡，不建模、不产包。**

## 1. 适用账号
05 执行账号。只改 `D:\work\05\`。

## 2. 前置（逐一读）
1. `D:\work\05\repo\docs\research\console-batch1\30_PS2低模样板预研卡.md` —— 285-B 产物（预研卡最新体例母本）。
2. `D:\work\05\repo\docs\research\console-batch1\26_N64低模样板预研卡.md` —— 任天堂系先例（品类最接近）。
3. `D:\work\05\repo\docs\research\console-batch1\31_PS2产包准备卡.md` —— 产包字段口径参照。
4. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— 「Nintendo GameCube」条目（自查 id，只读；缺则如实标注不新建）。
5. `D:\work\05\repo\docs\research\console-batch2\18_第二批主机研究卡.md` —— 主机史实底本。

## 3. 交付物
- [ ] `D:\work\05\repo\docs\research\console-batch1\32_GameCube低模样板预研卡.md`（≥2500 字节）：①低模拆分方案（5-8 件，节点名=node_id，纯色无贴图、顶点 100-4000 预算——GameCube 方块机身+提手+手柄）；②尺寸/配色参数表（无源标 [需核实]）；③识别件与动画候选（光盘盖开合、手柄识别件）；④BIOS/ROM 红线（只清单级引用，emulator 保守 none）；⑤目录方案预告（条目回填方案或「待增补」标注，不新建）。
- [ ] 静态验收：五要素齐 + 不建模、不产包、不碰 jsonl。
- [ ] `D:\work\05\repo\docs\TASK-295-B_完成报告.md`。

> 边界：不建模、不产包、不改 jsonl；不下载 ROM/BIOS/贴图；不改 01/02/03/04 线。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：
1. `py -3.7 .\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
2. 预研卡自证：贴字节数（>2500）+ 五节标题命中 + 「需核实」条数。
3. 改动清单自证：只新增 1 份 md + 完成报告。

## 5. 红线
不建模、不产包、不改 jsonl；不下载 ROM/BIOS/二进制/贴图；参数无来源标 [需核实]；只改 05 目录；完成报告 500–600 字（不含日志块）；不含 git 条款。

## 6. 积分预算上限
≤ 100 积分（本轮 05 线共 13 个子任务，合计 1300 workbuddy）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-295-B_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、五份前置、交付物与边界、三条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；若 30 号预研卡体例与本文不一致，以 30 号为准并在漂移节回写。
