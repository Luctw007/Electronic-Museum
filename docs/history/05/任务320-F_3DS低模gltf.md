# 任务 319-F · Nintendo 3DS 低模样板 glTF

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-F · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，不越线改 01/02/03/04。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\26_3DS与PSVita掌机低模样板预研卡.md`（319-E 3DS 节，部件/尺寸/配色）
- `D:\work\05\repo\content\nintendo-ds\assemblies\`（掌机翻盖低模体例母本）
- `D:\work\05\repo\content\nintendo-ds\assemblies\MESHES.md`（掌机低模结构体例）

## 3. 交付物
`D:\work\05\repo\content\nintendo-3ds\assemblies\` 下 6 件低模 gltf + `MESHES.md`：chassis / top_screen / touch_screen / cartridge_slot / shoulder_buttons / battery_compartment。节点名 = node_id；baseColorFactor 纯色无贴图；识别件：top_screen（裸眼 3D 上屏）、touch_screen（下触屏）、cartridge_slot（3DS 卡带槽），在 MESHES.md 标注。本包**不建** meta.json / annotations / 目录 jsonl。

## 4. 验收（可执行核对清单）
- [ ] 6 件 gltf JSON 可解析；每件节点名 == node_id
- [ ] 每件顶点 >100 且 <4000；base64 解码字节数 == 声明 byteLength
- [ ] baseColorFactor 全部 0–1；无 textures/ 引用（纯色）
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] 尺寸/配色沿用 26 号预研卡，无源处标 [需核实]

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；3DS 固件/ROM 只清单级引用；未建 meta/annotations/目录 jsonl；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 500–650 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-F_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含 node_id 清单、体例引用与验收命令，无需另查外部任务书即可执行。
