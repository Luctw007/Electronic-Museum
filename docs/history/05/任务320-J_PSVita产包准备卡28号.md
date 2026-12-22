# 任务 319-J · PSVita 产包准备卡（console-batch2 28 号）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-J · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯文档准备卡。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\26_3DS与PSVita掌机低模样板预研卡.md`（319-E PSVita 节）
- `D:\work\05\repo\docs\research\console-batch2\25_PSP产包准备卡.md`（索尼掌机准备卡体例母本）
- `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-HH-000046）

## 3. 交付物
`D:\work\05\repo\docs\research\console-batch2\28_PSVita产包准备卡.md`（≥2500 字节）。内容：产包字段清单（id=psvita / era=2011 / category=game-console / manufacturer=Sony / emulator 保守 none / media_hint=cartridge（PSVita 专用卡带有枚举，显式说明）/ output_sinks=handheld_lcd+speaker / components 拆分建议 arm_cortex_a9_cpu / gpu / ram / sound_ic）+ 目录条目方案（G-HH-000046）+ BIOS/ROM 红线 + 需核实清单。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/目录方案/BIOS 红线/需核实/红线自检）
- [ ] 「需核实」条数充足；media_hint=cartridge 显式说明
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl

## 5. 红线
未产包、未改目录 jsonl、未建模；不下载 ROM/BIOS/二进制/贴图；PSVita 固件/ROM 只清单级引用；参数无来源标 [需核实]。

## 6. 预算
积分 ≤230 · 预估 500–650 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-J_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含字段清单口径、目录条目号与红线，无需另查外部任务书即可执行。
