# 任务 213-A 第二批 10 号设备包 · SPARCstation 1（全链，emulator=none 保守形态）

> 编号：213-A（03 线·本轮编号 213 的 A 任务）
> 性质：第二批第 10 台设备包，从定案表 v2 草案「第 10 台 SPARCstation 1」领取，走「资料→百科→建模→标注→反链」全链。研究卡 `02_SPARCstation1.md`（证据 S113–S115）已由 193-B 就绪，产包口径卡 `03_SPARCstation1产包口径卡.md` 已由 208-B 就绪（**emulator="none" 保守裁决**：QEMU sparc 需核实、无 bone 不写 qemu；SunOS/Solaris 镜像红线）。**不下发二进制、不下 SunOS/Solaris 镜像。**

## 1. 适用账号

03 线内容账号（设备包与目录流水线）。

## 2. 前置（执行前必读，绝对路径）

- 研究卡（母本）：`D:\work\03\repo\docs\research\hall-workstation\02_SPARCstation1.md`（证据 S113–S115）
- 产包口径卡（208-B 产物，runtime/THIRD_PARTY 口径依据）：`D:\work\03\repo\docs\research\hall-workstation\03_SPARCstation1产包口径卡.md`
- 定案表（第 10 台 SPARCstation 1，目录 `C-WS-000005`）：`D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md`
- 同厅包（annotations/百科口径对齐）：`D:\work\03\repo\content\next\`（hall-workstation 同厅，NeXT）
- 规范与校验器：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md` + `规范增补_v0.6.3.md`；`D:\work\02\repo\tools\validate\validate.py`、`model_check.py`
- 门禁：`D:\work\01\repo\01\scripts\verify_all.py`、`catalog_ingest.py`
- 目录活跃文件（回填反链）：`D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl` + `_v2.md`（`C-WS-000005` 现为 planned）

## 3. 交付物（绝对路径）

1. 研究卡复用（193-B 已产，本任务不重建；如有史实补充，回填 `02_SPARCstation1.md` 并标证据 S110 起）
2. 内容包 `D:\work\03\repo\content\sparcstation-1\`：
   - `meta.json`：id=`sparcstation-1`、era=1989、category 对齐目录 taxonomy「计算机/工作站」（以 validate 枚举口径为准）、manufacturer=Sun Microsystems、description 五字段齐备；sources 每条带 type/license/accessed_at
   - `runtime.json`：**`emulator="none"`**（208-B 保守裁决）、media_hint=`disk`（按研究卡/口径卡口径，无源标 [需核实]）、output_sinks=display+audio、input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`）
   - `assemblies\`：占位盒 glTF（whole + 主机/显示器/键盘/鼠标/外设等 6 件）+ `assemblies\MESHES.md`
   - `annotations\annotations.json`：≥30 条（flow ≥10 叙事锚点 + role 20–200 字含「在整机」；type 仅 role/flow/anim）
   - `encyclopedia.md`：≥2500 汉字（底本=研究卡史实节，保留 [S113]…）
   - `THIRD_PARTY.md`：三件套 + QEMU 需核实声明（不写 qemu 后端）+ **SunOS/Solaris 镜像红线**（不入库、不下载、只清单级引用）
3. 目录反链：`计算机大类_目录_v2.jsonl` 中 `C-WS-000005` → status=done、device_id=sparcstation-1、research_doc=hall-workstation/02_SPARCstation1.md（`_v2.md` 同步）

**flow 叙事锚点建议**（落 flow 前核实，无源标「需核实」仅进 encyclopedia/MESHES）：RISC 走向桌面、Sun 黄金年代、SPARC 架构、与 DEC/HP 工作站竞争、UNIX 工作站普及、Internet 时代节点、开放式硬件生态。

## 4. 验收（必须贴日志）

1. `py -3.7 D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\sparcstation-1` → 全 PASS / 0 FAIL，贴输出
2. `py -3.7 D:\work\02\repo\tools\validate\model_check.py D:\work\03\repo\content\sparcstation-1` → MR-01~04 全过，贴输出
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:sparcstation-1` → 全 PASS，贴输出
4. 反链后复测：`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --from-work --gate` → 错误 0（跨文件重复 0），贴输出

## 5. 红线

- 不下载 SunOS/Solaris 镜像/ROM/二进制/固件（只清单级引用，用户自备）
- 不编造史实：尺寸/参数/QEMU 许可无可靠来源一律标「需核实」；「需核实」只能进研究卡/encyclopedia/MESHES，不进 role/flow 标注（R-060）
- 只改 03 线目录（`content\sparcstation-1\`、`docs\catalog\计算机大类_目录_v2.*`、`docs\research\hall-workstation\`、报告文件），不碰 01/02/05 线
- 目录版本唯一治理：只在活跃「计算机 v2」回填，不得新增目录版本文件；发新版必撤旧版
- 目录 id `C-WS-000005` 已存在（planned），本次只回填字段、不新建条目、不产生重复 id

## 6. 积分预算

≤ 400 积分（设备包全链重活上限）。

## 7. 完成报告路径

`D:\work\03\repo\docs\TASK-213-A_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与 emulator 口径对齐结果）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
