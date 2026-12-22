# 任务 319-R · Apple II 游戏摇杆产包准备卡（apple-ii 28 号）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-R · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯文档准备卡。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\26_游戏外设低模样板预研卡.md`（319-P 摇杆节）
- `D:\work\05\repo\docs\research\console-batch1\31_PS2产包准备卡.md`（产包准备卡体例母本）
- `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`（P-IN-000013「摇杆」）

## 3. 交付物
`D:\work\05\repo\docs\research\apple-ii\28_游戏摇杆产包准备卡.md`（≥2500 字节）。内容：产包字段清单（id=apple-ii-joystick / era=1977 / category=input-device / manufacturer=Atari/多家 [需核实] / emulator=none / media_hint=none（无介质，纯输入外设）/ output_sinks=无（纯输入，不输出）/ components 拆分建议 stick_switch / button_switch / cable）+ 目录条目方案（P-IN-000013 回填，不新建）+ 接口红线（接 Apple II game_port，清单级引用）+ 需核实清单。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/目录方案/接口红线/需核实/红线自检）
- [ ] 「需核实」条数充足；media_hint=none 显式说明
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl

## 5. 红线
未产包、未改目录 jsonl、未建模；不下载 ROM/BIOS/二进制/贴图；接口/参数无来源标 [需核实]；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 500–650 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-R_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含字段清单口径、目录条目号与红线，无需另查外部任务书即可执行。
