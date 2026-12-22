# 任务 193-A 第二批 5 号设备包 · UNIVAC I（全链，无成熟模拟器形态）

> 编号：193-A（03 线·本轮编号 193 的 A 任务）
> 性质：第二批第 5 台设备包，从定案表 v2 草案「第 5 台 UNIVAC I」领取，走「资料→百科→建模→标注→反链」全链。研究卡 `11_UNIVAC1.md`（证据 S104–S105）已由 188-B 就绪。**模拟器无成熟实现（SIMH 候选，需核实），runtime 按 02 线 192-A 过闸口径预检卡写；若 192-A 未出，按保守口径 emulator=null + NOTE 提示，并在报告标「待与 192-A 对齐」。不下发二进制、不下 ROM/磁带镜像。**

## 1. 适用账号
03 线内容账号（设备包与目录流水线）。

## 2. 前置（执行前必读，绝对路径）
- 研究卡（母本，模拟器/史实/拆解已就绪）：`D:\work\03\repo\docs\research\hall-mainframe\11_UNIVAC1.md`（证据 S104–S105）
- 定案表（第 5 台 UNIVAC I，目录 `C-MF-000050`）：`D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md`
- 02 线过闸口径预检卡（本任务 runtime 口径依据，同轮产出，若未出则保守口径）：`D:\work\02\repo\docs\UNIVAC1_过闸口径预检卡.md`
- 大型机厅同构包（runtime/annotations 口径对齐）：`D:\work\03\repo\content\pdp8\` 与 `D:\work\03\repo\content\hp-2100\`（emulator 预留形态）
- 研究卡模板与上轮产包（体例参照）：`D:\work\03\repo\docs\research\hall-mainframe\10_HP2100.md`、`D:\work\03\repo\content\hp-2100\`
- 规范与校验器：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md` + `规范增补_v0.6.3.md`；`D:\work\02\repo\tools\validate\validate.py`、`model_check.py`
- 门禁：`D:\work\01\repo\01\scripts\verify_all.py`、`catalog_ingest.py`
- 目录活跃文件（回填反链）：`D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl` + `_v2.md`

## 3. 交付物（绝对路径）
1. 研究卡复用（188-B 已产，本任务不重建；如有史实补充，回填 `11_UNIVAC1.md` 并标证据 S110 起）
2. 内容包 `D:\work\03\repo\content\univac-1\`：
   - `meta.json`：id=`univac-1`、era=1951、category=mainframe、manufacturer=Remington Rand（Eckert–Mauchly）、description 五字段齐备；sources 每条带 type/license/accessed_at
   - `runtime.json`：**emulator 按 192-A 口径**（保守=null 或 `simh-univac`（需核实）），media_hint=`tape`，output_sinks=indicator_lamps+terminal（+printer，若研究卡支持），input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`）
   - `assemblies\`：占位盒 glTF（whole + 主机柜/控制台/磁带机/打印机/操作台等 6 件）+ `assemblies\MESHES.md`
   - `annotations\annotations.json`：≥30 条（flow ≥10 叙事锚点 + role 20–200 字含「在整机」；type 仅 role/flow/anim）
   - `encyclopedia.md`：≥2500 汉字（底本=研究卡史实节，保留 [S104]…）
   - `THIRD_PARTY.md`：三件套 + 模拟器「需核实」声明 + 磁带/ROM 红线声明（未下载）
3. 目录反链：`计算机大类_目录_v2.jsonl` 中 `C-MF-000050` → status=done、device_id=univac-1、research_doc=hall-mainframe/11_UNIVAC1.md（`_v2.md` 同步）

**flow 叙事锚点建议**（落 flow 前核实，无源标「需核实」仅进 encyclopedia/MESHES）：1951 首台交付美国人口普查局的商用电子计算机、1952 总统大选预测（CBS 直播，Eisenhower 胜出）、Eckert–Mauchly 团队（ENIAC 原班）、水银延迟线存储器、磁带机 I/O、UNIVAC I 与 IBM 竞争、真空管（约 5000 根）、十进制串行运算、控制台操作。

## 4. 验收（必须贴日志）
1. `py -3.7 D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\univac-1` → 84 PASS / 0 FAIL，贴输出
2. `py -3.7 D:\work\02\repo\tools\validate\model_check.py D:\work\03\repo\content\univac-1` → MR-01~04 全过，贴输出
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:univac-1` → 全 PASS，贴输出
4. 反链后复测：`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --from-work --gate` → 错误 0（跨文件重复 0），贴输出

## 5. 红线
- 不下载 ROM/磁带镜像/二进制/固件（模拟器无成熟实现，只写「需核实」预留，不下发二进制）
- 不编造史实：参数/定价/销量/许可无可靠来源一律标「需核实」；「需核实」只能进研究卡/encyclopedia/MESHES，不进 role/flow 标注（R-060）
- 只改 03 线目录（`content\univac-1\`、`docs\catalog\计算机大类_目录_v2.*`、`docs\research\hall-mainframe\`、报告文件），不碰 01/02/05 线
- 目录版本唯一治理：只在活跃「计算机 v2」回填，不得新增目录版本文件；发新版必撤旧版
- 目录 id `C-MF-000050` 已存在（planned），本次只回填字段、不新建条目、不产生重复 id

## 6. 积分预算
≤ 400 积分（设备包全链重活上限）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-193-A_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与 emulator 口径对齐结果）。

## 8. 自包含
接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
