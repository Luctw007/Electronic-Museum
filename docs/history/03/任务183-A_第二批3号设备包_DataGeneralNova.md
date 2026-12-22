# 任务183-A 第二批 3 号设备包 · Data General Nova（全链）

> 编号：183-A（03 线·下一轮编号 183 的 A 任务）
> 性质：第二批第 3 台设备包，从 173-A 候选名单 40 号领取，走「资料→百科→建模→标注→反链」全链。目标模拟器 = Open SIMH Nova（本机可编译），只写「目标模拟器预留登记」，不下发二进制。

## 1. 适用账号
03 线内容账号（设备包与目录流水线）。

## 2. 前置（执行前必读，绝对路径）
- 取件名单（40 号 Data General Nova，A 档）：`D:\work\03\repo\docs\catalog\第二批候选31-60_名单_v1.md`
- 定案表 v2 草案（第 3 台，目录 id `C-MC-000027`，Open SIMH 可编译，百科需补）：`D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md`
- 上轮样板（体例参照，只参照不复制）：`D:\work\03\repo\content\altair-8800\`（meta/runtime/assemblies/annotations/encyclopedia/THIRD_PARTY）
- 研究卡模板（七节：史实/尺寸依据/部件分解/L1-L3 拆解/模拟器/出处/叙事锚点）：`D:\work\03\repo\docs\research\hall-personal-batch2\09_Altair8800.md`
- 小型机同构包（runtime/annotations 口径对齐）：`D:\work\03\repo\content\pdp8\`（emulator=simh-pdp8、category=minicomputer、media_hint=tape、sinks=indicator_lamps+terminal、input_map 拨键口径）
- 规范：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md` + `规范增补_v0.6.3.md`
- 校验器：`D:\work\02\repo\tools\validate\validate.py`、`D:\work\02\repo\tools\validate\model_check.py`
- 门禁：`D:\work\01\repo\01\scripts\verify_all.py`、`D:\work\01\repo\01\scripts\catalog_ingest.py`
- 目录活跃文件（回填反链对象，jsonl + 同名 md 同步）：`D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl`、`计算机大类_目录_v2.md`

## 3. 交付物（绝对路径）
1. 研究卡：`D:\work\03\repo\docs\research\hall-mainframe\09_DataGeneralNova.md`
   - 七节齐全；证据编号续 **S98** 起（Altair 卡用 S94–S97），并回填 `hall-mainframe\06_证据包索引.md`
   - 目标模拟器 = Open SIMH Nova（本机可编译），只写交付要求、不下发二进制、不下 ROM/纸带镜像
2. 内容包 `D:\work\03\repo\content\data-general-nova\`：
   - `meta.json`：id=`data-general-nova`、era=1969、category=minicomputer、manufacturer=Data General、description 五字段齐备；sources 每条带 type/license/accessed_at（type 枚举 documentation 等、license 枚举 cc/licensed/visual_reference_only）
   - `runtime.json`：emulator=`simh-nova`（预留登记，槽位 reserved）、media_hint=`tape`、output_sinks=indicator_lamps+terminal、input_map 8 动作（拨键口径对齐 pdp8，键名 `^KEY_[A-Z0-9_]+$`）
   - `assemblies\`：占位盒 glTF（whole 整机 + 前面板/CPU 板/内存背板/电源/I-O 接口等 6 件，节点名=node_id，真实尺寸写 MESHES.md）+ `assemblies\MESHES.md`
   - `annotations\annotations.json`：≥30 条（**flow ≥10** 叙事锚点 + role 20–200 字且须含「在整机」；type 枚举仅 role/flow/anim）
   - `encyclopedia.md`：≥2500 汉字（底本=研究卡史实节，保留来源编号 [S98]…）
   - `THIRD_PARTY.md`：三件套 + SIMH Nova 预留登记 + ROM/纸带红线声明（未下载）
3. 目录反链：`计算机大类_目录_v2.jsonl` 中 `C-MC-000027` → `status=done`、`device_id=data-general-nova`、`research_doc=hall-mainframe/09_DataGeneralNova.md`（`计算机大类_目录_v2.md` 同步）

**flow 叙事锚点建议**（落成 flow 前先核实，无源标「需核实」仅进 encyclopedia/MESHES，不进 flow/role）：低价小型机约 8 千美元起（需核实）、Edson de Castro 出走 DEC 创立 Data General、与 PDP-8/PDP-11 正面竞争、16 位架构、前面板拨键 + 跑灯操作、磁芯内存、纸带装载、「Nova=新星」命名、国产 DJS-130 为 Nova 兼容仿制（中国小型机仿制史支线，需核实）。

## 4. 验收（必须贴日志）
1. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\data-general-nova` → 84 PASS / 0 FAIL，贴输出
2. `python D:\work\02\repo\tools\validate\model_check.py D:\work\03\repo\content\data-general-nova` → MR-01~04 全过，贴输出
3. `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:data-general-nova` → 全 PASS，贴输出
4. 反链后复测：`python D:\work\01\repo\01\scripts\catalog_ingest.py --from-work --gate` → 错误 0（跨文件重复 0），贴输出

## 5. 红线
- 不下载 ROM/二进制/纸带镜像/固件（Open SIMH Nova 只写「目标模拟器预留登记」，二进制由用户自备进 slots）
- 不编造史实：参数/定价/销量/许可无可靠来源一律标「需核实」；R-060——「需核实」只能进研究卡/encyclopedia/MESHES，不得进 role/flow 标注文本
- 只改 03 线目录（`D:\work\03\repo\content\data-general-nova\`、`docs\research\hall-mainframe\`、`docs\catalog\计算机大类_目录_v2.*` 与报告文件），不碰 01/02/05 线
- 目录版本唯一治理：只在活跃「计算机 v2」回填，不得新增目录版本文件；发新版必撤旧版
- 目录 id `C-MC-000027` 已存在（planned），本次只回填字段、不新建条目、不产生重复 id

## 6. 积分预算
≤ 400 积分（设备包全链：研究卡 + 百科 + 建模 + 标注 + 反链，重活上限）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-183-A_完成报告.md`（贴第 4 章全部日志，含开放问题与「需核实」清单）。

## 8. 自包含
接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
