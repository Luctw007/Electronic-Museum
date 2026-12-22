# 任务 235-A（05 线）：VHS 录像机设备包（家电影音厅第二台完整产包）

> 编号：235-A（05 线·本轮编号 235 的 A 任务，与 235-B 同批配套）
> 性质：家电影音厅第二台 **VHS 录像机完整产包**——承接 215-A 低模样板（6 件 gltf 已齐）与 15 号预研卡，走「低模入链 → meta/runtime → 百科 → 标注 → THIRD_PARTY → 目录反链」全链（对齐 230-A CRT 产包先例）。VHS 无模拟器（静态 + 磁带加载动画），`emulator="none"`。**本任务为设备包重活，积分预算豁免 05 线轻量约束（见第 6 章）。**

## 1. 适用账号

05 线执行账号（AppleII/游戏机线，家电外设 + 游戏机 + 手持谱系）。

## 2. 前置（执行前必读，绝对路径）

- 预研卡（母本，尺寸/配色标 [需核实]）：`D:\work\05\repo\docs\research\console-batch1\15_VHS录像机预研卡.md`
- 低模样板（入链对象，6 件已齐）：`D:\work\05\repo\content\vhs-vcr\assemblies\`（215-A 产物）+ `MESHES.md`
- CRT 产包先例（本任务体例母本）：`D:\work\05\repo\content\crt-tv\`（230-A 产物：meta/runtime/annotations/百科/THIRD_PARTY 全链体例）
- 收官核对卡（产包排期）：`D:\work\05\repo\docs\research\console-batch1\19_家电影音厅建模收官核对卡.md`
- 规范与校验器：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md`；`D:\work\02\repo\tools\validate\validate.py`、`model_check.py`
- 门禁：`D:\work\01\repo\01\scripts\verify_all.py`、`catalog_ingest.py`
- 目录活跃文件（回填反链）：`D:\work\05\repo\` 或 03 线家电影音目录（`家电影音与外设大类_目录_v2.jsonl`，CRT 已回填 A-TV-000003 的先例，VHS 对应条目以实际为准）

## 3. 交付物（绝对路径）

1. 内容包 `D:\work\05\repo\content\vhs-vcr\` 补全（assemblies 已有，新增）：
   - `meta.json`：id=`vhs-vcr`（建议命名，待与 02 线目录规范对齐）、era 整数化（按预研卡年代取代表年份，参照 CRT era=1980 先例）、category=appliance、manufacturer=通用（品类代表）、description 五字段齐备；sources 每条带 type/license/accessed_at
   - `runtime.json`：**`emulator="none"`**、media_hint=`none`（或 cassette，以预研卡/先例口径为准）、output_sinks=display+speaker、input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`）
   - `annotations\annotations.json`：≥30 条（flow ≥10 叙事锚点 + role 20–200 字含「在整机」；type 仅 role/flow/anim；磁带加载动画用 anim 承载，head_drum 旋转识别件标注）
   - `encyclopedia.md`：≥2500 汉字（底本=15 号预研卡史实节）
   - `THIRD_PARTY.md`：三件套 + 无模拟器声明 + 无介质声明
2. **目录条目回填**：`家电影音与外设大类_目录_v2.jsonl` 中 VHS 对应条目（以实际为准）status→done、device_id→vhs-vcr（`_v2.md` 同步；若条目不存在则如实标注待新建/待 allocate）。
3. `D:\work\05\repo\docs\TASK-235-A_完成报告.md`（见第 7 章）。

**flow 叙事锚点建议**（落 flow 前核实，无源标「需核实」仅进 encyclopedia/MESHES）：家庭录像革命（1976 VHS 诞生）、录下回看、格式大战（VHS vs Betamax）、磁带加载机构、磁头鼓旋转、租赁录像带时代。

## 4. 验收（必须贴日志）

1. `py -3.7 D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\vhs-vcr` → 全 PASS / 0 FAIL，贴输出
2. `py -3.7 D:\work\02\repo\tools\validate\model_check.py D:\work\05\repo\content\vhs-vcr` → MR-01~04 全过，贴输出
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:vhs-vcr` → 全 PASS，贴输出
4. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 预期 49/49 全 PASS、rc=0，贴输出
5. 目录条目状态自证：贴回填 diff 或「待新建/待 allocate」登记。

## 5. 红线

- 不下载 ROM/二进制/贴图（纯低模 + 文档产包）
- 不编造史实：尺寸/配色/年代沿用预研卡，无源处标 [需核实]；「需核实」不进 role/flow 标注（R-060）
- 只改 05 目录（`content\vhs-vcr\`、报告文件）+ 目录条目回填仅限授权范围；不碰 01/02/04 线
- 目录版本唯一治理：不新增目录版本文件；条目不存在则如实登记，不臆造
- 禁低质产出：产包全链齐、验收有日志；完成报告 500–600 字（不含日志块）

## 6. 积分预算

≤ 400 积分（**设备包全链重活，本轮豁免 05 线轻量约束**——家电影音第二台产包，对齐 230-A CRT 先例；235-B 仍维持轻量）。

## 7. 完成报告路径

`D:\work\05\repo\docs\TASK-235-A_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与目录条目状态）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
