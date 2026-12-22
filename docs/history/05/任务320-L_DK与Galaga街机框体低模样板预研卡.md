# 任务 319-L · Donkey Kong 与 Galaga 街机框体低模样板预研卡（arcade）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-L · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯文档预研卡（双机合卡）。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\街机经典名作框体产包准备卡_v1.md`（街机框体字段口径母本）
- `D:\work\05\repo\docs\research\arcade-10\街机10台_参数卡_v1.md`（街机参数体例）
- `D:\work\05\repo\content\space-invaders-arcade\`（街机框体产包最近先例）
- `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-AC-000009「Donkey Kong」、G-AC-000012「Galaga」，只读）

## 3. 交付物
`D:\work\05\repo\docs\research\arcade-10\Donkey Kong与Galaga街机框体低模样板预研卡_v1.md`（≥2500 字节）。内容：分 Donkey Kong / Galaga 两节，各含①低模拆分方案（各 8 件：cabinet / control_panel / coin_door / crt_display / joystick / button / mainboard / speaker，DK 加 marquee 灯箱可选，节点名=node_id，纯色无贴图、顶点 100-4000）；②尺寸/配色参数表（无源标 [需核实]）；③识别件与动画候选（coin_door 投币门、joystick 摇杆、button 按键）；④街机 ROM 红线（FR-E3，只清单级引用，emulator 保守 none，MAME `dkong`/`galaga` 驱动候选 [需核实]）；⑤目录方案预告（G-AC-000009 / G-AC-000012 回填，不新建）。**不建模、不产包、不碰 jsonl。**

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；两节各五要素齐
- [ ] 「需核实」条数充足；media_hint=none（街机 ROM）已预告标注
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl

## 5. 红线
不建模、不产包、不改 jsonl；不下载 ROM/BIOS/二进制/贴图；街机 ROM 只清单级引用（FR-E3）；参数无来源标 [需核实]；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 550–700 字（双机合卡）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-L_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含双机 node_id 清单、体例引用、目录条目号与红线，无需另查外部任务书即可执行。
