# 任务 230-B（05 线）：PlayStation 低模样板预研卡（20 号，游戏机线回归）

> 编号：230-B（05 线·本轮编号 230 的 B 任务，与 230-A 同批配套）
> 性质：**轻量预研卡**——游戏机线回归：05 线现有 7 台主机包（apple-ii/atari-2600/famicom/game-boy/neo-geo-mvs/sega-md/sfc），console-batch2 已有 `15_PlayStation研究卡`。本任务产出 **PlayStation 低模样板预研卡**（20 号，含建模尺寸依据 + 部件分解草图），为后续低模样板 glTF 备料。**本任务不做 gltf/产包/目录改动，纯预研卡。**

## 1. 适用账号

05 线执行账号（AppleII/游戏机线，家电外设 + 游戏机 + 手持谱系）。

## 2. 前置（执行前必读，绝对路径）

- PlayStation 研究卡（母本，史实/模拟器）：`D:\work\05\repo\docs\research\console-batch2\15_PlayStation研究卡.md`
- 低模样板预研卡先例（体例对齐）：`D:\work\05\repo\docs\research\console-batch1\11_Atari2600_低模样板预研卡.md`、`12_GameBoy_低模样板预研卡.md`
- 05 线已有包谱系（避免重复）：`D:\work\05\repo\content\`（现有 7 台主机 + 家电影音 5 台低模）
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（路径）

1. 新增 `D:\work\05\repo\docs\research\console-batch1\20_PlayStation低模样板预研卡.md`，含：
   - 机型/年代/归属谱系/是否已有包（无包）/定案理由（五要素，游戏机厅第五代主机锚点）；
   - 尺寸依据（标 [需核实]）；
   - 部件分解草图清单（整机 + 光驱/主板/电源/手柄接口/记忆卡槽等低模部件）；
   - 建模参数建议（低模 baseColorFactor 纯色无贴图，对齐 195-A Game Boy 低模口径）；
   - 模拟器/演示行（ePSXe/无头候选标 [需核实]，不下载 BIOS 红线）；
   - 出处清单 + [需核实] 标注。
2. `D:\work\05\repo\docs\TASK-230-B_完成报告.md`（见第 7 章）。
3. 本卡**不新增/不修改**任何 gltf、meta.json、annotations、目录 jsonl。

## 4. 验收（可执行核对清单，贴日志）

1. 预研卡文件存在且 >800 字节，贴字节数。
2. 五要素齐 + 部件草图 + 建模参数建议，贴命中行。
3. 「需核实」已标注，无编造史实断言。
4. 本任务只新增 20 号预研卡 + 完成报告两个文件，无其它文件改动。
5. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache`（如实记录；镜像 hp-2100 stale FAIL 则按 81-A 降级复跑贴两种口径）。
6. 完成报告 500–600 字，贴上述 1–5 项自查结果。

## 5. 红线

- 不下载 ROM/BIOS/二进制/贴图资源（纯预研卡；PS BIOS 红线只清单级引用）
- 不编造史实：机型参数无来源一律标「需核实」
- 只改 05 目录：仅新增 `console-batch1\20_PlayStation低模样板预研卡.md` 与 `docs\TASK-230-B_完成报告.md` 两个文件
- **不做 gltf、不动 meta.json / annotations / 目录 jsonl**：本任务是预研，产包在后续轮次
- 禁低质产出：五要素齐、部件草图可执行、来源可查

## 6. 积分预算

≤ 230 积分（轻量线，不得超出）。

## 7. 完成报告路径

`D:\work\05\repo\docs\TASK-230-B_完成报告.md`（正文 500–600 字，贴第 4 章核对清单结果）。

## 8. 自包含说明

接棒账号只读本文档即可执行；本任务产出仅两份 md（20 号预研卡 + 完成报告），不含 git 操作，推送由统筹统一收口。
