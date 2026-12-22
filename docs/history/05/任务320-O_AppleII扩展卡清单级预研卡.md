# 任务 319-O · Apple II 扩展卡与软件卡清单级预研卡（apple-ii 25 号）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-O · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯文档清单级预研卡（不产包、不建模）。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\10_定稿决策.md`（模拟器/槽位设备口径母本）
- `D:\work\05\repo\content\apple-ii\meta.json`（slot_array 八槽 + disk_controller 现状，只读）
- `D:\work\05\repo\docs\research\emu-eco\03_街机ROM_BIOS清单级引用.md`（ROM/BIOS 清单级引用红线）

## 3. 交付物
`D:\work\05\repo\docs\research\apple-ii\25_扩展卡与软件卡清单级预研卡.md`（≥2500 字节）。内容：Apple II 八槽扩展卡/软件卡清单级预研——Mockingboard / Phasor（声卡）、Language Card（16K 语言卡）、Z80 SoftCard（CP/M 卡）、80 列卡、SSC 串行卡、Disk II 控制器引导 ROM；每卡标注用途/槽位/含 ROM 与否/模拟器候选（MAME 槽位设备 [需核实]）；**全部只清单级引用、不产包、不下载 ROM/BIOS**。参数无源标 [需核实]。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；六类扩展卡/软件卡逐项命中
- [ ] 「需核实」条数充足；每卡 ROM/BIOS 红线显式标注
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl

## 5. 红线
纯清单级引用、不产包、不建模、不改 jsonl；不下载 ROM/BIOS/二进制/贴图；扩展卡 ROM/固件只清单级引用；参数无来源标 [需核实]；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 500–650 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-O_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含扩展卡清单、槽位口径与红线，无需另查外部任务书即可执行。
