# 任务185-A Apple II 正式低模样板（占位→低模）

> 编号：185-A（05 线·下一轮编号 185 的 A 任务，由统筹 2026-11-10 用户点名**提前发布**；185-B 将于下轮例行补齐）
> 性质：1.0 第一批建模样板——真跑三台之首台样板，后续 30 台按此工艺滚动。

## 1. 适用账号
05 线执行账号（AppleII/游戏机线，内容包 `apple-ii` 归属本线）。

## 2. 前置（执行前必读，绝对路径）
- 本线包现状：`D:\work\05\repo\content\apple-ii\`（meta.json 55 个 assemblies；`meshes\` 下 case/disk_ii/keyboard/mainboard 四个 gltf，**目前各为 1 个三角面的占位白模**，约 1.5KB/个）
- 包规范：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md` + `规范增补_v0.6.3.md`（重点：glTF 节点名=node_id 契约 R-090、mesh_ref 引用约定）
- 校验器用法：`D:\work\01\repo\01\scripts\verify_all.py --only pkg:apple-ii`
- 史实参考（只查不抄）：本线 `D:\work\05\repo\docs\research\apple-ii\` 证据包（尺寸比例以公开资料为准，无来源标「需核实」）

## 3. 交付物
1. 重制 4 个 glTF（保持文件名与路径不动，mesh_ref 引用不变）：
   - `meshes\case.gltf` —— 机箱主体：米色斜切顶盖、散热槽、通风格栅、电源灯孔位
   - `meshes\keyboard.gltf` —— 键盘：下凹键区 + 至少 3 排键帽示意（低模可整排拉条+顶面分格）
   - `meshes\disk_ii.gltf` —— Disk II 软驱：驱动器槽口、把手槽、指示灯
   - `meshes\mainboard.gltf` —— 主板：基板 + 8 个芯片块（排列示意，可加插槽条）
2. 每件 glTF 内**多材质分色**（pbrMetallicRoughness.baseColorFactor，不贴图、不引外部文件）：机箱米色(0.86,0.82,0.70)、键盘深棕(0.25,0.22,0.20)、主板绿(0.10,0.30,0.12)、芯片黑、金属灰(0.5,0.5,0.52) 等
3. 更新 `meshes\MESHES.md`：每件网格的三角面数、材质清单、制作口径（低模）、与 node_id 对应表
4. meta.json / annotations **不动**（transform 语义保持：模型原点在装配体原点，Y 向上、面朝 -Z；不得改装配体树）

## 4. 验收（必须贴日志）
1. `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:apple-ii` → 全 PASS，贴输出
2. `python D:\work\01\repo\01\scripts\verify_all.py --only catalog_ref` → REF-01/02/04 无新增 FAIL，贴输出
3. 每个 gltf 贴 JSON 自检：`meshes[].primitives[].attributes.POSITION` 对应 accessor 的 count（应 >100，且 <4000/件，保持低模口径）
4. 完成报告路径：`D:\work\05\repo\docs\TASK-185-A_完成报告.md`（800-1200 字，贴上述日志）

## 5. 红线
- 不下载 ROM/二进制/贴图资源（颜色全部用 baseColorFactor 数值，无外部贴图）
- 不编造史实：尺寸比例无来源标「需核实」
- 只改 05 线自己目录（`D:\work\05\repo\content\apple-ii\` 与报告文件）
- glTF 节点命名必须与 meta.json 的 node_id 契约一致（R-090），破坏契约=验收失败
- 禁低质产出：交付物必须贴日志、有字数下限

## 6. 积分预算
≤ 300 积分（这是建模样板，允许略高于轻量线，但不得超过）。

## 7. 自包含说明
接棒账号只读本文档即可执行；任务完成后由统筹统一收口镜像推送（本任务不含 git 操作）。
