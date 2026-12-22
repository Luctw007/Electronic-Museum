# 任务 190-A Atari 2600 低模样板 glTF 制作（占位盒 → 低模多材质）

> 编号：190-A（05 线·本轮编号 190 的 A 任务，与 190-B 同批配套）
> 性质：**建模落地**——把 185-B《Atari 2600 低模样板预研卡》的「尺寸 / 配色 / 面板布局」证据包落地成低模样板 glTF，对齐 185-A《Apple II 正式低模样板》口径（占位盒 → 低模、baseColorFactor 纯色、无贴图、无 LOD）。**只改 `atari-2600` 包内 glTF，不动 meta.json / annotations / 装配体树 / 文件路径。**

## 1. 适用账号
05 线执行账号（AppleII/游戏机线，内容包 `atari-2600` 归属本线）。

## 2. 前置（执行前必读，绝对路径）
- 预研卡（本任务落地对象，含六件尺寸表 / baseColorFactor 配色表 / 面板布局证据）：`D:\work\05\repo\docs\research\console-batch1\11_Atari2600_低模样板预研卡.md`
- 建模卡与验收清单（木纹横向 / 斜槽 45° / 六开关顺序 / 24 针金手指 / 三芯片位）：`D:\work\05\repo\docs\research\console-batch1\06_Atari2600_建模任务卡.md`、`07_Atari2600_建模验收清单.md`
- 本线包现状：`D:\work\05\repo\content\atari-2600\`（`assemblies\` 下 top_shell / bottom_shell / switch_panel / mainboard / cart_slot / cartridge 六个 gltf，**目前各为 8 顶点 / 12 三角面占位盒**）
- 185-A 建模体例（对齐范本，只参照）：`D:\work\05\repo\content\apple-ii\meshes\MESHES.md`（低模样板 MESHES.md 格式：三角面数 / 材质 baseColorFactor / 与 node_id 对应表）
- 占位盒尺寸口径：`D:\work\05\repo\content\atari-2600\assemblies\MESHES.md`（六件真实尺寸）
- 校验器（本任务只改 gltf 顶点/材质，自查参照）：`python D:\work\01\repo\01\scripts\verify_all.py --only pkg:atari-2600`

## 3. 交付物（路径）
1. `D:\work\05\repo\content\atari-2600\assemblies\` 下六个 gltf（**改**）：top_shell / bottom_shell / switch_panel / mainboard / cart_slot / cartridge 占位盒 → 低模多材质，文件名/路径/node_id/mesh_ref 不变，meta.json / annotations 不动：
   - 顶点数各 **>100 且 <4000**、三角面数各合理（低模口径）；
   - 材质全部用 `baseColorFactor` 数值（0–1，沿用预研卡配色表：木纹棕 0.45/0.30/0.15、米黄 0.82/0.80/0.62、绿 PCB 0.08/0.25/0.12、芯片黑、金属银 0.72/0.74/0.78、金手指金 0.85/0.70/0.20、指示灯红 0.90/0.20/0.10 等），无贴图、无外部文件；
   - 面板布局按预研卡：六开关顺序（电源/黑白彩色/选择/复位/左难度/右难度）+ 24 针金手指（2×12）+ DB9×2 手柄口 + RF 输出口 + 木纹顶面 + 前面板斜槽 45° + 三芯片位。
2. `D:\work\05\repo\content\atari-2600\assemblies\MESHES.md`（**改**）：更新为低模样板 MESHES.md 格式（三角面数 / 材质 baseColorFactor / 与 node_id 对应表）。
3. 完成报告：`D:\work\05\repo\docs\TASK-190-A_完成报告.md`（正文 500–600 字）。

## 4. 验收（可执行核对清单，贴日志）
1. 六 gltf 顶点数自检（POSITION accessor count 各 >100 且 <4000）——用脚本或手工贴六件顶点数
2. `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:atari-2600` → 全 PASS（预期 84 条 PASS / 0 FAIL），贴输出
3. `python D:\work\01\repo\01\scripts\verify_all.py --only catalog_ref` → FAIL 0，贴输出
4. 六件配色表每件 ≥1 条 baseColorFactor 数值且均落在 0–1
5. 完成报告 500–600 字，贴上述 1–4 项自查结果

## 5. 红线
- 不下载 ROM/二进制/贴图资源（颜色只用 baseColorFactor 数值，无外部贴图）
- 不编造史实：尺寸/比例沿用预研卡与 MESHES.md，无来源标「需核实」
- 只改 05 目录：仅改 `atari-2600\assemblies\` 六个 gltf + `assemblies\MESHES.md` + 完成报告；不动 meta.json / annotations / 其它包
- 节点名 = node_id（R-090 契约），mesh_ref 引用不变，装配体树不改
- 禁低质产出：贴顶点数 + 门禁日志 + 配色数值

## 6. 积分预算
≤ 320 积分（建模落地，重活上限；报告仍 500–600 字）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-190-A_完成报告.md`（正文 500–600 字，贴第 4 章核对清单结果）。

## 8. 自包含说明
接棒账号只读本文档即可执行；本任务产出仅改 `atari-2600` 包内 gltf 与 MESHES.md + 完成报告，不含 git 操作，推送由统筹统一收口。
