# 任务 195-A Game Boy 低模样板 glTF 制作（占位盒 → 低模多材质）

> 编号：195-A（05 线·本轮编号 195 的 A 任务，与 195-B 同批配套）
> 性质：**建模落地**——把 190-B《12_GameBoy_低模样板预研卡》的「尺寸 / 配色 / 面板布局」证据包落地成低模样板 glTF，对齐 190-A《Atari 2600 低模样板》口径（占位盒 → 低模、baseColorFactor 纯色、无贴图、无 LOD）。**只改 `game-boy` 包内 glTF，不动 meta.json / annotations / 装配体树 / 文件路径。**

## 1. 适用账号
05 线执行账号（AppleII/游戏机线，内容包 `game-boy` 归属本线）。

## 2. 前置（执行前必读，绝对路径）
- 预研卡（本任务落地对象，含六件尺寸表 / baseColorFactor 配色表 / 面板布局证据）：`D:\work\05\repo\docs\research\console-batch1\12_GameBoy_低模样板预研卡.md`
- 本线包现状：`D:\work\05\repo\content\game-boy\`（`assemblies\` 下 front_shell / back_shell / mainboard / screen_module / dpad_module / cartridge 六个 gltf，**目前各为占位盒**）
- 190-A 建模体例（对齐范本，只参照）：`D:\work\05\repo\content\atari-2600\assemblies\MESHES.md`（低模样板 MESHES.md 格式：三角面数 / 材质 baseColorFactor / 与 node_id 对应表）
- 占位盒尺寸口径：`D:\work\05\repo\content\game-boy\assemblies\MESHES.md`
- 校验器（本任务只改 gltf，自查参照）：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:game-boy`

## 3. 交付物（路径）
1. `D:\work\05\repo\content\game-boy\assemblies\` 下六个 gltf（**改**）：front_shell / back_shell / mainboard / screen_module / dpad_module / cartridge 占位盒 → 低模多材质，文件名/路径/node_id/mesh_ref 不变，meta.json / annotations 不动：
   - 顶点数各 **>100 且 <4000**、三角面数合理（低模口径）；
   - 材质全用 `baseColorFactor` 数值（0–1，沿用预研卡配色表：灰白 0.78/0.78/0.76、深灰按键区 0.35/0.35/0.38、绿 PCB 0.08/0.25/0.12、黄绿 LCD 0.55/0.65/0.30、芯片黑、金手指金 0.85/0.70/0.20 等），无贴图、无外部文件；
   - 面板布局按预研卡：十字方向键 + A/B 键 + START/SELECT + 屏幕 + 卡带槽 + 电源开关 + 音量旋钮 + 耳机孔 + 联机线口。
2. `D:\work\05\repo\content\game-boy\assemblies\MESHES.md`（**改**）：更新为低模样板 MESHES.md 格式。
3. 完成报告：`D:\work\05\repo\docs\TASK-195-A_完成报告.md`（正文 500–600 字）。

## 4. 验收（可执行核对清单，贴日志）
1. 六 gltf 顶点数自检（POSITION accessor count 各 >100 且 <4000）——贴六件顶点数
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:game-boy` → 全 PASS（FAIL 0），贴输出
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only catalog_ref` → FAIL 0，贴输出
4. 六件配色表每件 ≥1 条 baseColorFactor 数值且均落 0–1
5. 完成报告 500–600 字，贴上述 1–4 项自查结果

## 5. 红线
- 不下载 ROM/二进制/贴图资源（颜色只用 baseColorFactor 数值，无外部贴图）
- 不编造史实：尺寸/比例沿用预研卡与 MESHES.md，无来源标「需核实」
- 只改 05 目录：仅改 `game-boy\assemblies\` 六个 gltf + `assemblies\MESHES.md` + 完成报告；不动 meta.json / annotations / 其它包
- 节点名 = node_id（R-090 契约），mesh_ref 引用不变，装配体树不改
- 禁低质产出：贴顶点数 + 门禁日志 + 配色数值

## 6. 积分预算
≤ 320 积分（建模落地，重活上限；报告仍 500–600 字）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-195-A_完成报告.md`（正文 500–600 字，贴第 4 章核对清单结果）。

## 8. 自包含说明
接棒账号只读本文档即可执行；本任务产出仅改 `game-boy` 包内 gltf 与 MESHES.md + 完成报告，不含 git 操作，推送由统筹统一收口。
