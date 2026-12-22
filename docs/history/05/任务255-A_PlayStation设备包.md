# 任务 255-A（05 线）：PlayStation 设备包（游戏机线回归首台完整产包）

> 编号：255-A（05 线·本轮编号 255 的 A 任务，与 255-B 同批配套）
> 性质：游戏机线回归首台 **PlayStation 完整产包**——承接 235-B 低模样板（6 件 gltf 已齐）、20 号预研卡与 21 号产包准备卡（240-B 已出：目录 G-HC-000056 已存在 planned），走「低模入链 → meta/runtime → 百科 → 标注 → THIRD_PARTY → 目录反链」全链。**PS1 BIOS 红线：无 BIOS 时 emulator 保守 `none`**（DuckStation/ePSXe/PCSX 候选标需核实）。**本任务为设备包重活，积分预算豁免 05 线轻量约束（见第 6 章）。**

## 1. 适用账号

05 线执行账号（AppleII/游戏机线）。

## 2. 前置（执行前必读，绝对路径）

- 预研卡（20 号，母本）：`D:\work\05\repo\docs\research\console-batch1\20_PlayStation低模样板预研卡.md`
- 产包准备卡（21 号，字段清单/id 方案/BIOS 红线）：`D:\work\05\repo\docs\research\console-batch1\21_PlayStation产包准备卡.md`
- PlayStation 研究卡（模拟器/史实）：`D:\work\05\repo\docs\research\console-batch2\15_PlayStation研究卡.md`
- 低模样板（入链对象，6 件已齐）：`D:\work\05\repo\content\playstation\assemblies\`（235-B 产物）+ `MESHES.md`
- 完整包先例（体例母本）：`D:\work\05\repo\content\apple-iie\`（210-A 游戏机/主机产包先例）
- 规范与校验器：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md`；`D:\work\02\repo\tools\validate\validate.py`、`model_check.py`
- 门禁：`D:\work\01\repo\01\scripts\verify_all.py`、`catalog_ingest.py`
- 目录活跃文件（回填反链）：游戏机目录（G-HC-000056「PlayStation」已存在 planned，以实际文件为准）

## 3. 交付物（绝对路径）

1. 内容包 `D:\work\05\repo\content\playstation\` 补全（assemblies 已有，新增）：
   - `meta.json`：id=`playstation`、era=1994、category=game-console（对齐 05 线游戏机谱系，以 schema 枚举口径为准）、manufacturer=Sony、description 五字段齐备；sources 每条带 type/license/accessed_at
   - `runtime.json`：**emulator 保守 `none`**（无 BIOS 时；若写候选具体名则须标 [需核实] 并 BIOS 红线）、media_hint=`cd_rom` 或 none（以准备卡/schema 口径为准）、output_sinks=display+speaker、input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`）
   - `annotations\annotations.json`：≥30 条（flow ≥10 叙事锚点 + role 20–200 字含「在整机」；type 仅 role/flow/anim；cd_drive 开合动画用 anim 承载）
   - `encyclopedia.md`：≥2500 汉字（底本=20 号预研卡史实节）
   - `THIRD_PARTY.md`：三件套 + **PS1 BIOS 红线**（不入库、不下载、只清单级引用）+ 模拟器候选需核实声明
2. **目录条目回填**：游戏机目录 `G-HC-000056「PlayStation」` status→done、device_id→playstation（`_v2.md` 同步；不新增目录版本文件）。
3. `D:\work\05\repo\docs\TASK-255-A_完成报告.md`（见第 7 章）。

**flow 叙事锚点建议**（落 flow 前核实，无源标「需核实」仅进 encyclopedia/MESHES）：光盘介质取代卡带、3D 图形家用机标配、游戏大众化转折点、PS1 首发阵容、与任天堂世嘉的三分天下。

## 4. 验收（必须贴日志）

1. `py -3.7 D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\playstation` → 全 PASS / 0 FAIL，贴输出
2. `py -3.7 D:\work\02\repo\tools\validate\model_check.py D:\work\05\repo\content\playstation` → MR-01~04 全过，贴输出
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:playstation` → 全 PASS，贴输出
4. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 预期 49/49 或更高全 PASS、rc=0，贴输出
5. 目录条目状态自证：贴 G-HC-000056 回填 diff。

## 5. 红线

- 不下载 PS1 BIOS/ROM/二进制/贴图（BIOS 红线只清单级引用，无 BIOS 时 emulator 保守 none）
- 不编造史实：尺寸/配色/参数沿用预研卡，无源处标 [需核实]；「需核实」不进 role/flow 标注（R-060）
- 只改 05 目录（`content\playstation\`、报告文件）+ 目录条目回填仅限授权范围；不碰 01/02/04 线
- 目录版本唯一治理：不新增目录版本文件（仅回填 G-HC-000056）
- 禁低质产出：产包全链齐、验收有日志；完成报告 500–600 字（不含日志块）

## 6. 积分预算

≤ 400 积分（**设备包全链重活，本轮豁免 05 线轻量约束**——游戏机线回归首台产包，对齐 210-A Apple IIe 先例；255-B 仍维持轻量）。

## 7. 完成报告路径

`D:\work\05\repo\docs\TASK-255-A_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与目录条目状态）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
