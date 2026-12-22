# 任务 330-M · WonderSwan 低模组装件（assemblies）

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯建模零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\34_WonderSwan掌机低模样板预研卡.md`（330-L 产出）
- `D:\work\05\repo\content\game-boy-color\assemblies\`（低模体例母本，6 件拆分）

## 3. 交付物
`D:\work\05\repo\content\wonderswan\assemblies\` 6 件低模 gltf：chassis 120 顶点、screen_module/d_pad/buttons/cartridge_slot/battery_compartment 各 104（均 >100 且 <4000）+ MESHES.md。识别件 screen_module（可旋转）/d_pad（横竖）/buttons/cartridge_slot 标注；未建 meta/annotations/目录 jsonl。

## 4. 验收（可执行核对清单）
- [ ] 6 件 gltf 顶点 120/104（>100 且 <4000）
- [ ] 节点名==node_id；base64 字节数==byteLength；baseColorFactor 0–1 无贴图
- [ ] 识别件 screen_module（可旋转）/d_pad（横竖）标注命中
- [ ] MESHES.md 顶点清单登记
- [ ] 未建 meta/annotations/目录 jsonl

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（仅手写低模顶点）；只改 05 目录；未改 jsonl、未建 meta/annotations；顶点数实测登记、不臆造；未动 01/02/03/04 线。

## 6. 预算
80（低模建模档，>40 文档档、≤230 预算栏）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-330-M_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 330-L 预研卡与 game-boy-color 低模体例；只交付低模与 MESHES.md，meta/annotations/jsonl 留待 330-N/O；可独立验收。
