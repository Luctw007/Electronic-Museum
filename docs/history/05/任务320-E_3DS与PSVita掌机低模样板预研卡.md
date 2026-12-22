# 任务 319-E · 3DS 与 PSVita 掌机低模样板预研卡（console-batch2 26 号）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-E · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，纯文档预研卡（双机合卡）。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\23_NDS与PSP掌机低模样板预研卡.md`（掌机预研卡最近先例，双机合卡体例）
- `D:\work\05\repo\docs\research\console-batch2\GameBoy掌机谱系参考资材清单_20261106.md`（掌机谱系母本）
- `D:\work\05\repo\docs\research\console-batch1\31_PS2产包准备卡.md`（产包字段口径参照）
- `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-HH-000045「Nintendo 3DS」、G-HH-000046「PlayStation Vita」，只读）

## 3. 交付物
`D:\work\05\repo\docs\research\console-batch2\26_3DS与PSVita掌机低模样板预研卡.md`（≥2500 字节）。内容：分 3DS / PSVita 两节，各含①低模拆分方案（3DS 6 件：chassis / top_screen / touch_screen / cartridge_slot / shoulder_buttons / battery_compartment；PSVita 6 件：chassis / screen / rear_touchpad / cartridge_slot / control_buttons / shoulder_buttons，节点名=node_id，纯色无贴图、顶点 100-4000）；②尺寸/配色参数表（无源标 [需核实]）；③识别件与动画候选（3DS=翻盖开合 + 卡带插拔 + 下屏触控；PSVita=背触板 rear_touchpad + 双摇杆 + 卡带插拔）；④BIOS/ROM 红线（只清单级引用，emulator 保守 none，3DS=Citra/Mikage、PSVita=Vita3K 候选 [需核实]）；⑤目录方案预告（G-HH-000045 / G-HH-000046 回填，不新建）。**不建模、不产包、不碰 jsonl。**

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；3DS/PSVita 两节各五要素齐
- [ ] 「需核实」条数充足；两机 media_hint=cartridge 显式说明已预告标注
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0（本机无 py -3.7 用 python 3.13）
- [ ] 未改任何 gltf / meta / annotations / 目录 jsonl；只新增本 md + 完成报告

## 5. 红线
不建模、不产包、不改 jsonl；不下载 ROM/BIOS/二进制/贴图；3DS/PSVita 固件/ROM 只清单级引用；参数无来源标 [需核实]；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 550–700 字（双机合卡）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-E_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含双机 node_id 清单、体例引用、目录条目号与红线，无需另查外部任务书即可执行。
