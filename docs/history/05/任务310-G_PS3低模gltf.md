# 任务 310-G · Sony PlayStation 3 低模样板 glTF

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 310-G · 待认领。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，不越线改 01/02/03/04。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch1\43_PS3低模样板预研卡.md`（部件分解/尺寸/配色，本任务以此为准）
- `D:\work\05\repo\content\playstation-2\assemblies\`（PS 系低模体例）
- `D:\work\05\repo\content\xbox\assemblies\MESHES.md`（第七代主机低模体例）

## 3. 交付物
`D:\work\05\repo\content\playstation-3\assemblies\` 下 8 件低模 gltf + `MESHES.md`：
chassis / blu_ray_drive / mainboard / power_supply / controller_port / hard_drive / controller / card_reader。
节点名 = node_id；baseColorFactor 纯色无贴图；识别件：blu_ray_drive（吸入式蓝光）、controller（Sixaxis/DualShock 3 手柄），在 MESHES.md 标注。本包**不建** meta.json / annotations / 目录 jsonl。

## 4. 验收（可执行核对清单）
- [ ] 8 件 gltf JSON 可解析；每件节点名 == node_id
- [ ] 每件顶点 >100 且 <4000；base64 解码字节数 == 声明 byteLength
- [ ] baseColorFactor 全部 0–1；无 textures/ 引用（纯色）
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0（本机无 py -3.7 用 python 3.13）
- [ ] 尺寸/配色沿用 43 号预研卡，无源处标 [需核实]

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；PS3 固件/ROM 只清单级引用；未建 meta/annotations/目录 jsonl；只改 05 目录。

## 6. 预算
积分 ≤230 · 预估 500–650 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-310-G_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含 node_id 清单、体例引用与验收命令，无需另查外部任务书即可执行。
