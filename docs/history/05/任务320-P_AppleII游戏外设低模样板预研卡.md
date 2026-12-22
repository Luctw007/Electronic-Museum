# 任务 319-P · Apple II 游戏外设低模样板预研卡（apple-ii 26 号）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-P · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯文档预研卡（双件合卡）。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\19_建模参数冻结表.md`（Apple II 线建模参数口径）
- `D:\work\05\repo\content\apple-ii\meta.json`（game_port 游戏接口现状，只读）
- `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`（P-IN-000013「摇杆」、P-IN-000008「游戏手柄」，只读）

## 3. 交付物
`D:\work\05\repo\docs\research\apple-ii\26_游戏外设低模样板预研卡.md`（≥2500 字节）。内容：分游戏摇杆 / 游戏手柄两节，各含①低模拆分方案（摇杆 5 件：base / stick / button / cable / base_plate；手柄 5 件：body / d_pad / buttons / cable / shoulder，节点名=node_id，纯色无贴图、顶点 100-4000）；②尺寸/配色参数表（无源标 [需核实]）；③识别件与动画候选（stick 摇杆摆动、button 按键按压）；④接口红线（接 Apple II game_port，只清单级引用、不产包）；⑤目录方案预告（P-IN-000013 / P-IN-000008 回填，不新建）。**不建模、不产包、不碰 jsonl。**

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；摇杆/手柄两节各五要素齐
- [ ] 「需核实」条数充足；接口口径（game_port）已标注
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl

## 5. 红线
不建模、不产包、不改 jsonl；不下载 ROM/BIOS/二进制/贴图；接口/参数无来源标 [需核实]；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 500–650 字（双件合卡）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-P_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含双件 node_id 清单、体例引用、目录条目号与红线，无需另查外部任务书即可执行。
