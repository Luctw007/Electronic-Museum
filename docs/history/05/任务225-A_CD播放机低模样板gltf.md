# 任务 225-A（05 线）：CD 播放机低模样板 glTF（家电影音厅最后一台建模）

> 编号：225-A（05 线·本轮编号 225 的 A 任务，与 225-B 同批配套）
> 性质：**低模样板建模**——承接 215-B 的 18 号 CD 预研卡，产出**低模样板 glTF**（占位盒 → 低模，baseColorFactor 纯色无贴图，对齐 205-A CRT 低模口径）。本任务完成后家电影音厅 5 台低模全部齐备。**只增不改：不动已有包、不动 meta/annotations/目录 jsonl；不做产包。**

## 1. 适用账号

05 线执行账号（AppleII/游戏机线，家电外设 + 游戏机 + 手持谱系）。

## 2. 前置（执行前必读，绝对路径）

- 预研卡（母本，部件草图 8 件 + 尺寸/配色标 [需核实]）：`D:\work\05\repo\docs\research\console-batch1\18_CD播放机预研卡.md`
- 低模样板先例（同厅口径母本）：`D:\work\05\repo\content\crt-tv\assemblies\`、`D:\work\05\repo\content\vhs-vcr\assemblies\`、`D:\work\05\repo\content\dvd-player\assemblies\`、`D:\work\05\repo\content\walkman-tpsl2\assemblies\`
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（路径）

1. 新增 `D:\work\05\repo\content\cd-player\assemblies\`：低模样板 glTF（按预研卡部件草图取 **6 件**：whole + 光盘托盘/激光头/前面板/电源/主板，节点名=node_id，每件顶点数 100~4000、baseColorFactor 纯色无贴图 0–1）+ `assemblies\MESHES.md`（低模样板格式，disc_tray 为可抽拉识别件标注）。
2. `D:\work\05\repo\docs\TASK-225-A_完成报告.md`（见第 7 章）。
3. **不新增/不修改**任何 meta.json、annotations、目录 jsonl（低模样板待产包轮次入链）。

## 4. 验收（可执行核对清单，贴日志）

1. 六件顶点数自检（POSITION accessor count，均 >100 且 <4000），贴数值。
2. 每件 ≥1 条 baseColorFactor 且数值 0–1，贴配色表。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache`（如实记录；镜像 stale 则按 81-A 降级复跑并贴两种口径）。
4. 本任务只新增 `cd-player\assemblies\` 六件 gltf + MESHES.md + 完成报告，无其它文件改动。
5. 完成报告 500–600 字，贴上述 1–4 项自查结果。

## 5. 红线

- 不下载 ROM/二进制/贴图（纯低模 glTF，baseColorFactor 纯色无贴图）
- 不编造史实：尺寸/配色沿用预研卡，无源处标 [需核实] 不改断言
- 只改 05 目录：仅新增 `content\cd-player\assemblies\` 与 `docs\TASK-225-A_完成报告.md`
- **不做 meta.json / annotations / 目录 jsonl**：低模样板待产包轮次入链
- 禁低质产出：六件顶点/配色达标、MESHES.md 低模格式

## 6. 积分预算

≤ 230 积分（轻量线，不得超出）。

## 7. 完成报告路径

`D:\work\05\repo\docs\TASK-225-A_完成报告.md`（正文 500–600 字，贴第 4 章核对清单结果）。

## 8. 自包含说明

接棒账号只读本文档即可执行；本任务不含 git 操作，推送由统筹统一收口。
