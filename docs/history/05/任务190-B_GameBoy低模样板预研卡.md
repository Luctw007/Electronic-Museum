# 任务 190-B Game Boy 低模样板预研卡（建模前置备料）

> 编号：190-B（05 线·本轮编号 190 的 B 任务，与 190-A《Atari 2600 低模样板 glTF 制作》同批配套）
> 性质：**轻量预研/备料卡**——为下一轮 `game-boy` 低模样板建模（占位→低模）备好「尺寸 / 配色 / 面板布局」证据包。**本任务不做 gltf、不动装配体**，与 185-B 同款轻量，是 190-A 建模的下一台备料。

## 1. 适用账号
05 线执行账号（AppleII/游戏机线，内容包 `game-boy` 归属本线）。

## 2. 前置（执行前必读，绝对路径）
- 本线包现状：`D:\work\05\repo\content\game-boy\`（meta.json / `assemblies\` 下各 gltf，**目前为占位盒**，真实尺寸居中于原点）
- 占位盒尺寸口径：`D:\work\05\repo\content\game-boy\assemblies\MESHES.md`（各件真实尺寸 + 未来目标外观表）
- 185-B 预研卡体例（本卡对齐范本，只读、不照抄其交付物）：`D:\work\05\repo\docs\research\console-batch1\11_Atari2600_低模样板预研卡.md`
- 185-A 低模样板 MESHES.md 格式参考：`D:\work\05\repo\content\apple-ii\meshes\MESHES.md`
- 本线研究（只查不抄）：`D:\work\05\repo\docs\research\console-batch1\` 下 Game Boy 相关卡（如有；无则标「需核实」来源）
- 校验器（本任务不改包，仅自查参照）：`python D:\work\01\repo\01\scripts\verify_all.py --only pkg:game-boy`

## 3. 交付物（路径）
1. 单份预研卡（唯一新增研究文件）：`D:\work\05\repo\docs\research\console-batch1\12_GameBoy_低模样板预研卡.md`，含四块：
   - **各件尺寸证据表**：Game Boy 各装配件（外壳上盖 / 下盖 / 主板 / 屏幕 / 按键板 / 卡带槽 等，以 `game-boy\assemblies\` 实际为准）各自长×宽×高（米，1:1），来源标注（占位盒 MESHES.md / 本线研究），无来源标「需核实」
   - **各件 baseColorFactor 配色表**：每件 ≥1 材质，sRGB 0–1 数值（灰白机身、深灰按键区、绿 LCD、深棕按键、芯片黑、金属触点等），沿用 185-A「不贴图、只用 baseColorFactor」口径
   - **面板布局证据**：十字方向键、A/B 键、START/SELECT 键、屏幕位置、卡带槽、电源开关、音量旋钮、耳机孔、联机线口（以 DMG-01 公开资料为参照，无来源标「需核实」）
   - **与后续建模卡的分工说明**：本卡=低模样板备料（baseColorFactor、无贴图、无 3 档 LOD），后续纹理建模卡（3 档 LOD、贴图、MR 规则）另排；不重复、不覆盖
2. 完成报告：`D:\work\05\repo\docs\TASK-190-B_完成报告.md`（正文 500–600 字）
3. 本卡**不新增 / 不修改**任何 gltf、meta.json、annotations（备料，建模在下一轮）

## 4. 验收（可执行核对清单，贴日志）
1. 预研卡文件存在且 >600 字节
2. 各件尺寸证据表**全件覆盖**，每件含「米」单位与来源列
3. 配色表每件 ≥1 条 baseColorFactor 数值，且数值均落在 0–1 区间
4. 面板布局证据含「十字键 + A/B 键 + START/SELECT + 屏幕」等要素（以公开资料为准，无来源标「需核实」）
5. `D:\work\05\repo\content\game-boy\` 下无任何文件被改动（本任务只新增 12 号预研卡 + 完成报告两个文件）
6. 完成报告 500–600 字，贴上述 1–5 项自查结果

## 5. 红线
- 不下载 ROM/二进制/贴图资源（颜色只用 baseColorFactor 数值，无外部贴图、无页面快照）
- 不编造史实：尺寸/比例无来源一律标「需核实」，不写"最著名 / 第一款"等无来源断言
- 只改 05 目录：仅新增 `console-batch1\12_GameBoy_低模样板预研卡.md` 与 `docs\TASK-190-B_完成报告.md` 两个文件
- **不做 gltf、不动 meta.json / annotations**：本任务是备料，建模在下一轮
- 禁低质产出：交付物必须贴来源、字数达标

## 6. 积分预算
≤ 230 积分（轻量线，不得超出）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-190-B_完成报告.md`（正文 500–600 字，贴第 4 章核对清单结果）。

## 8. 自包含说明
接棒账号只读本文档即可执行；本任务产出仅两份 md（12 号预研卡 + 完成报告），不含 git 操作，推送由统筹统一收口。
