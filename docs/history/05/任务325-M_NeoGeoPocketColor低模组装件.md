# 任务 325-M · Neo Geo Pocket Color 低模组装件

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯离线建模零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\30_GBC与NGPC掌机低模样板预研合卡.md`（325-I 产出）
- `D:\work\05\repo\content\game-boy-color\assemblies\`（325-J 低模体例母本）
- `D:\work\05\.workbuddy\scratch\gen_gltf.py`（生成器）

## 3. 交付物
`D:\work\05\repo\content\neo-geo-pocket-color\assemblies\` 6 件低模 gltf（chassis 120 顶点、其余 5 件各 104）+ `MESHES.md`：登记六件网格节点名、顶点数、识别件标注。

## 4. 验收（可执行核对清单）
- [ ] 6 件低模 gltf：chassis 120 顶点、其余各 104，均 >100 且 <4000
- [ ] 节点名==node_id；base64 字节数==byteLength；baseColorFactor 0–1 无贴图
- [ ] 识别件标注：d_pad（NGPC 特有 clicky 摇杆状 d_pad）/ buttons / cartridge_slot / screen_module 等
- [ ] MESHES.md 逐件登记节点名、顶点数、识别件
- [ ] 未建 meta/annotations/目录 jsonl

## 5. 红线
纯低模建模、零联网；不下载 ROM/BIOS/二进制/贴图；只改 05 目录；禁低质；无贴图引用；未建 meta/annotations/目录 jsonl。

## 6. 预算
40（轻量建模档，25–40 积分；预算栏 ≤230）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-325-M_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 325-I 预研卡与 325-J 低模体例、生成器，其余自足；仅产低模组装件，产包由 325-O 承接。
