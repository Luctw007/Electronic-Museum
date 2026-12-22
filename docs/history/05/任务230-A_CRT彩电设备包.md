# 任务 230-A（05 线）：CRT 彩色电视设备包（家电影音厅首台完整产包）

> 编号：230-A（05 线·本轮编号 230 的 A 任务，与 230-B 同批配套）
> 性质：家电影音厅首台 **CRT 彩色电视完整产包**——承接 205-A 低模样板（6 件 gltf 已齐）与 14 号预研卡，走「低模入链 → meta/runtime → 百科 → 标注 → THIRD_PARTY → 目录反链」全链。CRT 无模拟器（静态 + 原理动画），`emulator="none"`。**本任务为设备包重活，积分预算豁免 05 线轻量约束（见第 6 章）。**

## 1. 适用账号

05 线执行账号（AppleII/游戏机线，家电外设 + 游戏机 + 手持谱系）。

## 2. 前置（执行前必读，绝对路径）

- 预研卡（母本，尺寸/配色标 [需核实]）：`D:\work\05\repo\docs\research\console-batch1\14_CRT彩色电视预研卡.md`
- 低模样板（入链对象，6 件已齐）：`D:\work\05\repo\content\crt-tv\assemblies\`（205-A 产物）+ `MESHES.md`
- 收官核对卡（产包排期/字段清单）：`D:\work\05\repo\docs\research\console-batch1\19_家电影音厅建模收官核对卡.md`
- 完整包先例（产包口径母本）：`D:\work\05\repo\content\apple-iie\`（210-A 产物，meta/runtime/annotations/百科/THIRD_PARTY 体例）
- 规范与校验器：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md` + `规范增补_v0.6.3.md`；`D:\work\02\repo\tools\validate\validate.py`、`model_check.py`
- 门禁：`D:\work\01\repo\01\scripts\verify_all.py`、`catalog_ingest.py`

## 3. 交付物（绝对路径）

1. 内容包 `D:\work\05\repo\content\crt-tv\` 补全（assemblies 已有，新增）：
   - `meta.json`：id=`crt-tv`（建议命名，待与 02 线目录规范对齐）、era=1970s–90s（按预研卡口径）、category=appliance（对齐家电谱系，以 validate 枚举口径为准）、manufacturer=通用（CRT 彩电为品类代表，按预研卡口径）、description 五字段齐备；sources 每条带 type/license/accessed_at
   - `runtime.json`：**`emulator="none"`**、media_hint=`none`（无介质）、output_sinks=display+speaker（按预研卡口径）、input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`）
   - `annotations\annotations.json`：≥30 条（flow ≥10 叙事锚点 + role 20–200 字含「在整机」；type 仅 role/flow/anim；旋钮原理动画用 anim 承载）
   - `encyclopedia.md`：≥2500 汉字（底本=14 号预研卡史实节）
   - `THIRD_PARTY.md`：三件套 + 无模拟器声明 + 无介质声明
2. **目录条目**：CRT 彩电目录条目待 02 线 allocate（本任务先以建议 id `crt-tv` 产包，目录条目/反链在 id allocate 后回填——若 02 线已有家电目录可回填则如实回填；无目录版本文则如实标注「待 allocate」并记录）。
3. `D:\work\05\repo\docs\TASK-230-A_完成报告.md`（见第 7 章）。

**flow 叙事锚点建议**（落 flow 前核实，无源标「需核实」仅进 encyclopedia/MESHES）：客厅中心的影音时代、CRT 显像管原理、旋钮/遥控交互变迁、与 VHS/DVD 的家庭影音生态、广播电视时代。

## 4. 验收（必须贴日志）

1. `py -3.7 D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\crt-tv` → 全 PASS / 0 FAIL，贴输出
2. `py -3.7 D:\work\02\repo\tools\validate\model_check.py D:\work\05\repo\content\crt-tv` → MR-01~04 全过，贴输出
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:crt-tv` → 全 PASS，贴输出
4. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache`（如实记录；镜像 hp-2100 stale FAIL 则按 81-A 降级复跑贴两种口径）
5. 目录条目状态自证：贴「待 allocate 登记」或回填 diff。

## 5. 红线

- 不下载 ROM/二进制/贴图（纯低模 + 文档产包）
- 不编造史实：尺寸/配色/年代沿用预研卡，无源处标 [需核实]；「需核实」不进 role/flow 标注（R-060）
- 只改 05 目录（`content\crt-tv\`、报告文件）+ 目录条目若回填仅限授权范围；不碰 01/02/04 线
- 目录版本唯一治理：不新增目录版本文件；id 待 allocate 则如实登记，不臆造 id 冲突
- 禁低质产出：产包全链齐、验收有日志；完成报告 500–600 字（不含日志块）

## 6. 积分预算

≤ 400 积分（**设备包全链重活，本轮豁免 05 线轻量约束**——家电影音首台产包，225-B 排期 CRT 为下一批首台；230-B 仍维持轻量）。

## 7. 完成报告路径

`D:\work\05\repo\docs\TASK-230-A_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与目录条目状态）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
