# 任务 295-D（05 线）：游戏机目录 planned 条目状态核对卡

> 编号：TASK-295-D · 所属：05 游戏机线 · 本轮 05 线共 13 个子任务（积分合计 1300 workbuddy）。
> 背景：游戏机目录 v2 大量 planned 条目（G-HC/G-HH/G-AC 等）。本任务做 planned 条目状态核对（五台产包 done 回填正确性 + 后续候选清单）。只改 05 目录，纯核对+文档。

## 1. 适用账号
05 执行账号。只改 `D:\work\05\`。

## 2. 前置（逐一读）
1. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl` —— 核对对象。
2. `D:\work\05\repo\docs\research\console-batch1\33_游戏机线产包收官核对卡_v1.md` —— 295-C 产物（五台收官状态，若同批未完成以任务书为准）。
3. `D:\work\01\repo\01\scripts\verify_all.py`。

## 3. 交付物
- [ ] `D:\work\05\repo\docs\research\console-batch1\34_游戏机目录planned核对_v1.md`（≥2000 字节）：①五台产包条目 done 回填核对表（G-HC-000055/62/64/65 + PlayStation 条目逐条）；②后续候选清单（planned 中按世代分组：第六代 PS2✓/GameCube/Xbox、掌机、街机板等）；③异常登记。
- [ ] `D:\work\05\repo\docs\TASK-295-D_完成报告.md`。

> 边界：不回填、不改 jsonl；不产包；不改 01/02/03/04 线。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\01\repo`（本机无 py -3.7 则用可用 python 3.x，报告中注明）：
1. `py -3.7 .\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0。
2. 核对卡自证：贴字节数（>2000）+ 五台回填核对表命中。
3. 改动清单自证。

## 5. 红线
不回填、不改 jsonl；不下载 ROM/BIOS/二进制/贴图；不臆造；只改 05 目录；完成报告 500–600 字（不含日志块）；不含 git 条款。

## 6. 积分预算上限
≤ 100 积分（本轮 05 线共 13 个子任务，合计 1300 workbuddy）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-295-D_完成报告.md`

## 8. 自包含说明
接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
