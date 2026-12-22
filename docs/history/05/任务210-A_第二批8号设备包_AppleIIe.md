# 任务 210-A（05 线）：第二批第 8 台 Apple IIe 设备包（id C-PC-000208 已分配）

> 编号：210-A（05 线·本轮编号 210 的 A 任务，与 210-B 同批配套）
> 性质：第二批第 8 台 Apple IIe 设备包（全链）。目录 id **C-PC-000208** 已由 202-A（02 线）分配，研究卡 `11_AppleIIe.md`（证据 S116–S118）已由 198-B 就绪。Apple IIe 系谱归 05 线管辖（173-A 名单），本任务由 05 线产包并**新建目录条目回填**。模拟器 MAME（apple2e 驱动，许可「需核实」），Kickstart/ROM 红线。**本任务为设备包重活，积分预算豁免 05 线轻量约束（见第 6 章）。**

## 1. 适用账号

05 线执行账号（AppleII/游戏机线）。

## 2. 前置（执行前必读，绝对路径）

- 研究卡（母本）：`D:\work\03\repo\docs\research\hall-personal-batch2\11_AppleIIe.md`（证据 S116–S118，只读复用）
- id 分配记录：`D:\work\02\repo\docs\1x待办清单_v1.md` §六（Apple IIe = C-PC-000208，202-A 分配，只读）
- 同系谱包（口径母本）：`D:\work\05\repo\content\apple-ii\`（Apple II 完整包，runtime/annotations 口径对齐）
- 规范与校验器：`D:\work\02\repo\docs\内容包与目录规范_v0.6.md` + `规范增补_v0.6.1.md` + `规范增补_v0.6.3.md`；`D:\work\02\repo\tools\validate\validate.py`、`model_check.py`
- 门禁：`D:\work\01\repo\01\scripts\verify_all.py`、`catalog_ingest.py`
- 目录活跃文件（**新建条目**回填）：`D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl` + `_v2.md`（Apple IIe 条目本不存在，需新建，id=C-PC-000208）

## 3. 交付物（绝对路径）

1. 内容包 `D:\work\05\repo\content\apple-iie\`：
   - `meta.json`：id=`apple-iie`、era=1983、category=personal（对齐目录 taxonomy「计算机/个人机」）、manufacturer=Apple、description 五字段齐备；sources 每条带 type/license/accessed_at
   - `runtime.json`：emulator 对齐研究卡口径（MAME apple2e「需核实」；保守写 `mame`（需核实）或对齐 apple-ii 包既有写法，以 02 线 schema 与研究卡为准）、media_hint=`floppy`、output_sinks=display+audio、input_map 8 动作（键名 `^KEY_[A-Z0-9_]+$`）
   - `assemblies\`：占位盒 glTF（whole + 主机/键盘/显示器/软驱/电源等 6 件）+ `assemblies\MESHES.md`
   - `annotations\annotations.json`：≥30 条（flow ≥10 叙事锚点 + role 20–200 字含「在整机」；type 仅 role/flow/anim）
   - `encyclopedia.md`：≥2500 汉字（底本=研究卡史实节，保留 [S116]…）
   - `THIRD_PARTY.md`：三件套 + MAME 需核实声明 + **Apple IIe ROM 红线**（Monitor ROM + Applesoft BASIC 不入库、不下载、只清单级引用）
2. **目录新建条目 + 回填**：`计算机大类_目录_v2.jsonl` 新增 Apple IIe 条目（id=`C-PC-000208`、name=Apple IIe、era=1983、taxonomy_path 对齐「计算机/个人机/Apple 系」、status=done、device_id=apple-iie、research_doc=hall-personal-batch2/11_AppleIIe.md），`_v2.md` 同步。
3. `D:\work\05\repo\docs\TASK-210-A_完成报告.md`（见第 7 章）。

**flow 叙事锚点建议**（落 flow 前核实，无源标「需核实」仅进 encyclopedia/MESHES）：Apple II 长寿产品线中坚、1983 发布、教育市场主力、Monitor ROM 固件机制、与 IBM PC 竞争、第三方扩展卡生态。

## 4. 验收（必须贴日志）

1. `py -3.7 D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\apple-iie` → 全 PASS / 0 FAIL，贴输出
2. `py -3.7 D:\work\02\repo\tools\validate\model_check.py D:\work\05\repo\content\apple-iie` → MR-01~04 全过，贴输出
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --only pkg:apple-iie` → 全 PASS，贴输出
4. 目录新建+回填后复测：`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --from-work --gate` → 错误 0（跨文件重复 0），贴输出；并贴新条目 jsonl 原文（id=C-PC-000208 无重复自证）

## 5. 红线

- 不下载 Apple IIe ROM（Monitor ROM/Applesoft BASIC）/磁盘镜像/二进制/固件（只清单级引用，用户自备）
- 不编造史实：尺寸/主频/内存/销量/MAME 许可无可靠来源一律标「需核实」；「需核实」只能进研究卡/encyclopedia/MESHES，不进 role/flow 标注（R-060）
- 只改 05 线目录（`content\apple-iie\`、报告文件）+ 03 线目录文件（`docs\catalog\计算机大类_目录_v2.*` 新建条目回填，202-A 回填指引授权），不碰 01/02/04 线
- 目录版本唯一治理：只在活跃「计算机 v2」新建条目，不得新增目录版本文件；id=C-PC-000208 不重复、不新建其它条目

## 6. 积分预算

≤ 400 积分（**设备包全链重活，本轮豁免 05 线轻量约束**——Apple IIe 系谱归 05 线 + id 已由 02 线分配，产包不可再拖；210-B 仍维持轻量）。

## 7. 完成报告路径

`D:\work\05\repo\docs\TASK-210-A_完成报告.md`（贴第 4 章全部日志，含「需核实」清单与目录新建条目自证）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（镜像推送由统筹统一收口）。
