# 任务 310-K · Switch 产包准备卡（console-batch1 48 号）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 310-K · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯文档准备卡。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch1\44_Switch低模样板预研卡.md`
- `D:\work\05\repo\docs\research\console-batch1\38_GameCube产包准备卡.md`（体例母本）
- `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-HC-000084）

## 3. 交付物
`D:\work\05\repo\docs\research\console-batch1\48_Switch产包准备卡.md`（≥2500 字节）。内容：产包字段清单（id=nintendo-switch / era=2017 / category=game-console / manufacturer=Nintendo / emulator 保守 none / media_hint=cartridge（卡带有枚举）/ components 拆分建议）+ 目录条目方案（G-HC-000084）+ BIOS/ROM 红线（Yuzu/Ryujinx 仅清单级标注、不计数）+ 需核实清单。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/目录方案/BIOS 红线/需核实/红线自检）
- [ ] 「需核实」条数充足；Yuzu/Ryujinx 仅清单级标注显式声明
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl

## 5. 红线
未产包、未改目录 jsonl、未建模；不下载 ROM/BIOS/二进制/贴图；Switch 固件/ROM 只清单级引用；Yuzu/Ryujinx 因法律风险仅清单级标注；参数无来源标 [需核实]。

## 6. 预算
积分 ≤230 · 预估 500–650 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-310-K_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含字段清单口径、目录条目号与红线，无需另查外部任务书即可执行。
