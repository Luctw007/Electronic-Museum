# 内容包 README 模板 v9

> 03 线 TASK-378-Q 交付。承接 373-Q 的 v8 母本（`docs/内容包README模板_v8.md`），**v8 全文原样保留**（含 §1.6.5 手机派生与 §2.5 转产原创行第二批），本轮在 v8 之上新增两条口径：**便携一体机（luggable）内容包派生口径**（378-B osborne-1，新增 §1.6.6）、**转产包 THIRD_PARTY 原创行滚动口径（第三批）**（378-F vax11，新增 §2.6）；另补 §0 的「v8→v9 变更点」表、§六 两条自检项、§七 两档放行清单（§7.6 / §7.7，清单扩为七档）。
> 本模板只作文档，**不产包、不修改任何现有包、不动任何 jsonl**；复制到 `content/<device-id>/README.md` 时按实际设备改写尖括号占位，交付前必须确认无尖括号残留。
>
> v8 原说明（保留）：03 线 TASK-373-Q 交付。承接 368-Q 的 v7 母本（`docs/内容包README模板_v7.md`），**v7 全文原样保留**（含 §1.6.4 同族派生与 §2.4 转产原创行），本轮在 v7 之上新增两条口径：**手机功能机内容包派生口径**（373-B nokia-5110，新增 §1.6.5）、**转产包 THIRD_PARTY 原创行滚动口径（第二批）**（373-F hp-2100，新增 §2.5）；另补 §0 的「v7→v8 变更点」表、§六 两条自检项、§七 两档放行清单（§7.4 / §7.5，清单扩为五档）。
> 本模板只作文档，**不产包、不修改任何现有包、不动任何 jsonl**；复制到 `content/<device-id>/README.md` 时按实际设备改写尖括号占位，交付前必须确认无尖括号残留。
>
> v7 原说明（保留）：03 线 TASK-368-Q 交付。承接 363-Q 的 v6 母本（`docs/内容包README模板_v6.md`），**v6 全文原样保留**（含 v5 与 363-B/363-F 两节，不改一字），本轮在 v6 之上新增两条口径：**同族多型号内容包派生口径**（368-B Atari 800XL，新增 §1.6.4）、**转产包 THIRD_PARTY 原创行滚动口径**（368-F data-general-nova，新增 §2.4），并补 §0 的「v6→v7 变更点」表与 §七「交付前检查清单」。
>
> v6 原说明（保留）：03 线 TASK-363-Q 交付。承接 358-Q 的 v5 母本（`docs/内容包README模板_v5.md`），合入本轮两条新增口径：**五件套占位盒阶段 README 要点**（363-B Atari 400 五件套）、**多件套占位盒转产真实网格 README 说明要点**（363-F altair-8800 六件套）。v5 全文原样保留，本节仅在 v5 之上新增，不动 v5 原文。

## 〇、定位与变更点（v3→v4、v4→v5、v5→v6、v6→v7、v7→v8、v8→v9）

README 是**作者交接文档**：说明这个包由哪些文件构成、每个字段写什么、怎么验、哪些事不能做。校验器 `validate.py` 只读 `meta.json` / `runtime.json` / `THIRD_PARTY.md` / `annotations/annotations.json`（见脚本 docstring），**不校验 README**，所以 README 写错不会直接 FAIL，但会误导下一位作者——真正的硬闸门永远是第五节的验收命令。

### v3→v4 变更点（353-Q 交付）

| 变更项 | v3 口径 | v4 口径 | 来源 |
|---|---|---|---|
| THIRD_PARTY 红线段 | 必填，含「未下载」即可（口径 B） | **必填，优先使用严格关键词**（不下载/不随附/用户自备，口径 A）；「未下载」可接受但不推荐 | 353-K：9/34 过口径 A，34/34 过口径 B |
| annotations 孤儿 | 自定义脚本自查「定义→引用无孤儿」 | **以 validate.py 内置规则为权威判定**；自定义脚本仅供参考，不作为 FAIL 依据 | 353-L：5 包 validate FAIL 0、孤儿 0 |
| runtime.media_hint 枚举 | 列了 7 个值 | **明确合法值**：`none`/`cartridge`/`disk`/`firmware`/`tape`/`cd_rom`/`floppy`（`cassette` 非法） | 353-C：amstrad-cpc464 验证 |
| runtime.output_sinks surface | 列了 8 个值 | **明确合法值**：`external_crt`/`internal_crt`/`terminal`/`speaker`/`led`/`indicator_lamps`（`screen` 非法） | 353-C 验证 |
| runtime.input_map 键 | 列了 KEY_ 前缀 | **明确合法键**：`power`/`reset`/`enter`/`escape`/`space`/`ctrl`/`alt`，对应 KEY_POWER 等 | 353-C 验证 |
| annotations role 文本 | 无特殊限制 | **role 标注文本不得含「需核实」**（R-060）；「需核实」只放 encyclopedia.md | 353-C 验证 R-060 |

### v4→v5 变更点（358-Q 交付）

| 变更项 | v4 口径 | v5 口径 | 来源 |
|---|---|---|---|
| THIRD_PARTY 原创网格登记 | 件②登记表列 6 档，但未明确转产真实网格如何入表 | 转产真实网格后，**每个 glTF 增行登记**，许可分档写 **`原创`**（R-091 `ORIGINAL_TIERS` 含 原创/自产/original/original_work，该档免 URL/日期硬校验），来源 URL 写「（03 线自制）」，日期写转产日期 | 358-F：pdp11 增 5 行原创网格登记 |
| 占位盒→真实网格替换 | §1.6 只写「可使用 16 顶点/24 三角面真实网格」，未给替换步骤 | **同名覆盖（G5 口径）**：`mesh_ref` 路径与根节点 `name=node_id` 不变，glTF 同名覆盖；`transform` 按真实外形重排；`MESHES.md` 改写为真实网格说明；换网格后 01 侧 AABB 拾取复验 | 348-O G5 + 358-F pdp11 落地 |
| THIRD_PARTY 增行 | 未说明转产后如何更新 THIRD_PARTY | 转产**只增行、不改原行**：原参考条目（Wikipedia/bitsavers/CHM/SIMH）保持不变，仅新增原创网格行；落地表 6 列（资产/类型/许可分档/来源 URL/获取日期/说明） | 358-F pdp11、358-B atari-800 |

### v5→v6 变更点（363-Q 交付）

| 变更项 | v5 口径 | v6 口径 | 来源 |
|---|---|---|---|
| 五件套占位盒 README | §1.6 只给占位盒/真实网格通用口径，未给同系机型与占位 MESHES.md 落地样例 | 新增 §1.6.2：**同系机型共享研究卡不新建**（Atari 400 与 Atari 800 共用 `19_Atari800.md` S139）、机型差异落 description/annotations、占位 MESHES.md 逐件「未来目标外观 + 尺寸依据 + 资料来源」三列并标「需核实」、`emulator=none` 时 `bios_guide_url` 写「需自备 … 本包不随附」占位串 | 363-B：Atari 400 五件套，validate 78 PASS / 0 FAIL |
| 多件套转产真实网格 README | §1.6.1 给替换流程，无多件套（6 装配）转产落地样例 | 新增 §1.6.3：6 装配 `transform` 按真实尺寸重排并写入 MESHES.md 装配布局（机箱落地、前面板前置、背板/电源后置、板卡右置拔出示意）、MESHES.md 改写四要素表（网格构成/近似尺寸/三角面/资料来源）、THIRD_PARTY 逐 glTF 增行「原创」、model_check MR-01~04 复验 | 363-F：altair-8800 六件套，validate 84 PASS / 0 FAIL、MR-01~04 全过 |

### v6→v7 变更点（368-Q 交付）

| 变更项 | v6 口径 | v7 口径 | 来源 |
|---|---|---|---|
| 同族多型号内容包派生 | §1.6.2 只讲「同系机型共享研究卡不新建」（363-B Atari 400 与 800 并列，各自独立研究卡引用），未给「从已产包派生新型号包」的落地口径 | 新增 §1.6.4：以 `content/atari-800` 为母包派生 `atari-800xl`，五件套文件名/节点名/`mesh_ref` 原样沿用；共享研究卡 `docs/research/hall-personal-batch2/19_Atari800.md`；机型差异（64KB、全行程键盘、两个手柄口、PBI、6502C）必须在 `meta` / `annotations` / `encyclopedia` / `THIRD_PARTY` / `MESHES` 五处逐处改写；`validate` 78 PASS / 0 FAIL 自证 | 368-B：atari-800xl 五件套 |
| 转产包 THIRD_PARTY 原创行滚动 | §2.2 的 v5 注只给「转产当轮每 glTF 增一行原创」，未给二次转产/滚动增行的核对口径与「原行不动」的 diff 判据 | 新增 §2.4：6 个 glTF 同名覆盖、逐件增「原创」行、日期写转产日、原有第三方行（SIMH/Wikipedia/CHM）不动、件①声明与红线段同步改写；`model_check` MR-01~04 复验，validate 84 PASS / 0 FAIL | 368-F：data-general-nova 六件套 |
| 交付前检查清单 | §六 为字段级「交接自检清单」，没有按交付类型分档的放行闸 | 新增 §七：按「模板/文档交付」「同族派生新产包」「占位盒转产包」三档给交付前逐项检查，作为 §六 的上位放行清单 | 368-Q（本轮） |

### v7→v8 变更点（373-Q 交付）

| 变更项 | v7 口径 | v8 口径 | 来源 |
|---|---|---|---|
| 手机功能机内容包派生 | v7 §1.6.4 只给电脑同族派生（Atari 800→800XL：五件套、`cartridge`、共享机箱家族），未覆盖 `category=phone` 的固定运行时口径与卖点雷区 | 新增 §1.6.5：以 `nokia-3310` 派生 `nokia-5110`，6 件 glTF + `whole` 汇总；固定 `category=phone`、`media_hint=firmware`、sinks=`handheld_lcd`+`speaker`、`emulator=none`、`bios_required=false`、`input_map` 7 键；`meta`/`annotations`/`encyclopedia`/`THIRD_PARTY`/`MESHES` 五处改写 1998、Xpress-on、单色 84×48、**无 Snake 卖点**；validate 84 PASS / 0 FAIL、百科 2,615 汉字 | 373-B：nokia-5110 |
| 转产包原创行滚动（第二批） | v7 §2.4 只给首轮转产（368-F data-general-nova：整包首次换网格），未给已含原创行的二次滚动、原行计数与署名惯例 | 新增 §2.5：6 个 glTF 同名覆盖、逐件增「原创」行、日期 2026-12-08、原 4 条第三方行（SIMH / Wikipedia×2 / CHM，均 2026-11-13）一字不动、`model_check` MR-01~04 复验（6 网格 FAIL 0 / WARN 0）、validate 84 PASS / 0 FAIL；并明确**转产不改 `meta.authors`**（hp-2100 仍署 TASK-188-A） | 373-F：hp-2100 |
| 交付前检查清单 | §七 三档（模板/文档、同族派生、占位盒转产），无手机包与第二批转产档 | 新增 §7.4「手机功能机派生包」、§7.5「转产包·原创行滚动第二批」，§七 由三档扩为五档（§7.1~§7.5） | 373-Q（本轮） |

### v8→v9 变更点（378-Q 交付）

| 变更项 | v8 口径 | v9 口径 | 来源 |
|---|---|---|---|
| 便携一体机（luggable）内容包派生 | v8 §1.6.5 只覆盖 `category=phone` 的手机派生，未覆盖「内置 CRT + 折叠键盘 + 双软驱」的便携一体机形态 | 新增 §1.6.6：以 `nokia-5110` 的六件套骨架为参照、按 `30_Osborne1产包口径卡.md` 派生 `osborne-1`，7 装配（`whole` + 6 件）+ 17 元件；固定 `category=personal-computer`、`media_hint=floppy`、sinks=`internal_crt`+`speaker`、`emulator=none`、`bios_required=false`、`input_map` 11 键；五处改写 1981 / CP/M / 双软驱 / 折叠键盘 / 奥斯本效应；validate 84 PASS / 0 FAIL、百科 2,988 汉字 | 378-B：osborne-1 |
| 转产包原创行滚动（第三批） | v8 §2.5 只给「已含原创行的二次滚动」（hp-2100：6 件 + 6 原创行，原件字节 1886→2937），未给「网格数少于装配数」「原件仅 4 行第三方」的第三次滚动口径 | 新增 §2.6：5 个 glTF 同名覆盖（装配 6 = `whole` + 5 件）、逐件增「原创」行、日期 2026-12-09、原 4 条第三方行（Wikipedia×2 / bitsavers / SIMH，均 2026-11-03）一字不动、件①声明与文首导语同步改写；`budget_check` 逐件实读顶点 16 / 三角面 24，`model_check` MR-01~04 全过，validate 78 PASS / 0 FAIL | 378-F：vax11 |
| 交付前检查清单 | §七 五档（模板/文档、同族派生、占位盒转产、手机派生、转产第二批） | 新增 §7.6「便携一体机派生包」、§7.7「转产包·原创行滚动第三批」，§七 由五档扩为七档（§7.1~§7.7） | 378-Q（本轮） |

---

## 一、模板骨架

```text
content/<device-id>/
├── README.md                  # 本文（交接文档，不参与校验）
├── meta.json                  # 设备身份、装配/部件树、来源
├── runtime.json               # 模拟器、输出通道、输入映射
├── annotations/
│   └── annotations.json       # role / flow / anim 标注定义
├── encyclopedia.md            # C1 百科卡（≥2500 汉字）
├── THIRD_PARTY.md             # 第三方清册（三件套 + 红线段）
└── assemblies/  或  meshes/   # glTF 资产
```

### 1.1 meta.json

| 字段 | 填写要点 | 常见坑 |
|---|---|---|
| `meta.id` | kebab-case，与目录名严格一致，如 `pdp8`、`amstrad-cpc464` | 大写、下划线、与目录名不符直接 FAIL（R-020） |
| `meta.name.zh` / `name.en` | 中文名放 zh，英文原名放 en | 纯字符串旧结构触发 localized 回退警告（R-087） |
| `meta.spec_version` | 固定 `"0.2"` | 写 `0.1` 或 `0.2.1` 均 FAIL（R-071） |
| `meta.version` | 三段 semver，如 `1.0.0` | `1.0`、`v1.0.0` 不合法 |
| `meta.engine_min_version` | 与目标引擎对齐，如 `0.1.0` | 缺字段直接 FAIL |
| `meta.precision_level` | `L1`–`L4`，静态模型一般 `L2` | 写数字或小写 FAIL |
| `meta.era` | **整数年份**，`1880 ≤ era ≤ 当年+1` | **不得 null、不得 estimated**；估计值同时置 `verify: true` |
| `meta.manufacturer` | 官方厂商名，保留原文大小写 | 中文厂商名不塞这里，放 description |
| `meta.category` | 与目录登记同一词表，如 `personal-computer` | 自造词会导致目录对不齐 |
| `meta.description` / `intro` | description 一句话；intro 建议 zh/en 双语 | intro 只有 zh 会触发回退警告 |
| `meta.sources[]` | 每项必带 `type` / `title` / `url`（http/https）/ `license` / `accessed_at`（`YYYY-MM-DD`） | `license` 只认 `public_domain` / `cc` / `licensed` / `visual_reference_only` 四档（R-053） |
| `assemblies[]` / `components[]` | 每项必须有 `annotations` 数组（可为空数组） | id 小写蛇形；`mesh_ref` 路径必须真实存在（R-016） |

### 1.2 runtime.json

| 字段 | 填写要点 |
|---|---|
| `emulator` | 已接线后端 id（如 `simh-pdp8`）；未接线写 `"none"`；**必须与 gateway.py EMULATORS 注册一致**（353-P：altair-8800 引用 simh-altair8800 但未注册，属缺口） |
| `version` / `system` | 模拟器或包版本字符串；`system` 为后端可识别的系统名 |
| `media_hint` | **枚举（7 值）**：`none` / `cartridge` / `disk` / `firmware` / `tape` / `cd_rom` / `floppy`（`cassette` 非法，用 `tape`） |
| `bios_required` | 布尔；需要 ROM/BIOS 的机型必须 `true`，并填 `bios_guide_url` |
| `bios_guide_url` | 合规引导页 URL；`bios_required=false` 时可 `null`，但 THIRD_PARTY 红线段仍要写 |
| `output_sinks[].surface` | **枚举（6 值）**：`external_crt` / `internal_crt` / `terminal` / `speaker` / `led` / `indicator_lamps`（`screen` / `crt_display` / `handheld_lcd` 非法） |
| `input_map` | **键枚举（7 个）**：`power` / `reset` / `enter` / `escape` / `space` / `ctrl` / `alt`；值用 `KEY_POWER` / `KEY_RESET` 等；`keyboard` 作为键名非法 |

> v8 补注（实盘差异，不自行改规范化口径）：手机包的 `output_sinks[].surface` 使用 `handheld_lcd`，不在上表 6 值枚举内，但 `validate.py` 未报错（373-B/373-F 均 PASS）；`input_map` 也不走 7 键枚举，两套口径详见 §1.6.5。是否收窄枚举由 02 规范裁定，README 只如实登记。

### 1.3 annotations/annotations.json

- 结构为 `{ "annotations": [ { "id", "type", "target", "text" } ] }`，`type` 取 `role` / `flow` / `anim`。
- 覆盖要求：每个装配体至少一条 `*_role`；关键流程用 `*_flow`；需要演示动作才写 `*_anim`。
- `target` 必须指向真实存在的 assembly / component / node（R-015），`id` 全局唯一。
- **R-060 硬规则：role 标注的 `text` 字段不得含「需核实」**；不确定的内容放 encyclopedia.md 并标「需核实」，role/flow 标注文本保持干净。
- **孤儿判定以 validate.py 为权威**：自定义脚本统计的「定义未被引用」不作为 FAIL 依据，以 validate.py 输出为准（353-L 口径）。

### 1.4 encyclopedia.md（C1 百科卡）

- 字数：**≥2500 汉字**，建议写到 2,600 左右留余量。
- 史实句、参数、尺寸必须追到 `meta.sources` 或标「需核实」；「需核实」只能出现在 encyclopedia.md，不得出现在 annotations 的 role/flow 文本中。
- 标杆样例：`content/amstrad-cpc464/encyclopedia.md`（2,505 汉字，本批新产验证）。

### 1.5 THIRD_PARTY.md

三件套与红线段写法见第二节，此处不重复。

### 1.6 assemblies/（或 meshes/）

- glTF 节点名必须等于 `node_id`（小写蛇形），否则 R-090 FAIL。
- 占位阶段用原创单位盒（8 顶点 / 12 三角面）。
- **真实网格**（如 353-F pdp8 转产）：可使用 16 顶点 / 24 三角面（主盒+细节盒），灰色 [0.6,0.6,0.6]，metallic 0.1，roughness 0.7，并在 `assemblies/MESHES.md` 记录真实物理尺寸。

#### 1.6.1 占位盒→真实网格替换流程（v5 新增：348-O G5 口径，358-F pdp11 落地）

- **同名覆盖（G5）**：`mesh_ref` 路径保持不变、网格根节点 `name` 保持等于 `node_id`（R-090 / model_check MR-01），仅同名覆盖 glTF；若根节点名变更，须同步改 `meta.assemblies[].id`。
- **真实网格口径**：16 顶点 / 24 三角面（主体盒 + 细节盒）即满足 model_check MR-01~04；无贴图时 MR-03 直接 PASS；`precision_level=L2` 即 LOD1（单件 20,000 三角面上限）。
- **transform 重排**：占位盒阶段 `scale` 全为 1.0、`translation` 按 0.2/0.4/0.6/0.8 m 等距示意，换成真实外形后必须按真实尺寸重算 translation/scale，避免互相压叠。
- **MESHES.md 更新**：从「占位网格说明」改写为「真实网格说明」——逐件近似尺寸（米）+ 装配布局（meta.json transform），尺寸为调研近真值，须标「需核实」。
- **THIRD_PARTY 增行**：每个 glTF 增一行登记，许可分档「原创」，来源 URL 写「（03 线自制）」，日期写转产日期；原参考条目保持不变（详见 §2.2）。
- **跨线复验**：换网格后 AABB 变化，当轮由 01 线复验点选/高亮命中，03 线不触碰 01 线文件。

#### 1.6.2 五件套占位盒阶段 README 要点（v6 新增：363-B Atari 400 落地）

- **五件套件名**：`case` / `keyboard` / `cartridge_slot` / `motherboard` / `ports` 共 5 个 glTF，均为原创占位盒（8 顶点 / 12 三角面）；`meta.assemblies[]` 外层 `whole` 汇总 5 子件，`components[]` 把按键/芯片/端口下沉到对应 assembly。
- **同系机型共享研究卡，不新建独立研究卡**：Atari 400 与 Atari 800 同属 Atari 8 位电脑系列，`meta.sources` 与研究卡统一指向同系条目（363-B 用 `hall-personal-batch2/19_Atari800.md`，S139）；README 交接时注明「研究卡共用」，避免下一位作者误以为缺独立研究卡。
- **机型差异落 description / annotations，不落厂商名**：Atari 400 与 Atari 800 的主要外形差异在键盘（薄膜 vs 机械），落在 `description` 与 `membrane_keyboard` 注解里；`meta.manufacturer` 保持官方名 `Atari`。
- **占位阶段 MESHES.md 逐件写「未来目标外观 + 尺寸依据 + 资料来源」三列**，尺寸凡调研近真值一律标「需核实」，并注明「与同系机型共享机箱家族，正式建模以官方手册为准」。
- **`emulator=none` 配套写法**：未接线后端时 `runtime.emulator="none"`、`media_hint` 按真实介质填（Atari 400 为 `cartridge`）、`bios_required=true` 且 `bios_guide_url` 写「需自备 … 本包不随附」占位串（不写真实 URL），与 THIRD_PARTY 红线段口径 A 呼应。
- **验收基线**：363-B Atari 400 `validate.py` 78 PASS / 0 FAIL（R-042 三角面 12、R-090 网格节点名、R-060 标注无「需核实」全过）。

#### 1.6.3 多件套占位盒转产真实网格 README 说明要点（v6 新增：363-F altair-8800 落地）

- **六件套转产**：altair-8800 6 装配（`chassis` / `front_panel` / `cpu_board` / `s100_backplane` / `power_supply` / `expansion_card`）一次全部转产，每件 16 顶点 / 24 三角面（主体盒 + 细节盒），base64 内嵌，遵守 §1.6.1 同名覆盖口径（`mesh_ref` 与根节点 `name=node_id` 不变）。
- **transform 按真实外形重排并写进 MESHES.md 装配布局**：机箱（chassis）落地 `translation y=+0.09`；前面板前置（z=+0.24）；背板（z=−0.25）与电源（z=−0.35）后置；CPU 板与扩展卡右置「拔出示意」（x=+0.30，分列 y=+0.07 / +0.15）。README 须把这段布局与 meta.json transform 逐条对应，避免换网格后相互压叠。
- **MESHES.md 改写为四要素表**：`网格构成 | 近似尺寸（米） | 三角面 | 资料来源`，尺寸一律标「需核实」，文末加「原创简化模型、不含贴图、精确尺寸待手册核实」说明。
- **THIRD_PARTY 增行 6 条**：每 glTF 一行，许可分档「原创」、来源 URL「（03 线自制）」、日期写转产日期；原参考条目（SIMH / Wikipedia / CHM）保持不变。
- **model_check 复验**：363-F 6 网格 MR-01~04 全过（三角面 24 ≤ 20000、无贴图、无扩展）；换网格后 AABB 拾取复验由 01 线执行，03 线不触碰 01 线文件。
- **验收基线**：363-F altair-8800 `validate.py` 84 PASS / 0 FAIL、`model_check.py` MR-01~04 全过。

#### 1.6.4 同族多型号内容包派生 README 要点（v7 新增：368-B Atari 800XL 落地）

- **派生而非重起**：`atari-800xl` 由 `content/atari-800` 整包派生——五件套文件名、glTF 根节点名、`mesh_ref` 全部原样沿用（`case` / `keyboard` / `cartridge_slot` / `motherboard` / `ports`，均为 8 顶点 / 12 三角面原创占位盒），只改身份与文案。**不得新增第六件、不得改节点名**，否则同族包的装配树与拾取路径会发生漂移（R-090 / MR-01）。
- **共享研究卡，不新建独立卡**：`meta.sources` 与研究卡引用统一指向 `docs/research/hall-personal-batch2/19_Atari800.md`（证据段 S139，见 `hall-personal-batch2/05_证据包索引.md`）；368-B 包内 `encyclopedia.md` / `MESHES.md` 初稿曾标 [S141]（与 hall-phone/mainframe 续编段冲突），**368-T 收尾已统一修订为 S139/S140**，交付时仍以证据索引对账为准。
- **机型差异必须五处逐处改写**（照搬母包即等于史实错误）：
  - `meta.json`：`era` 1979→1983；`description`（模板要求 intro 时 zh/en 同步）写明 **64KB 内存、全行程键盘、两个手柄口、PBI 并行总线、6502C（Sally）**；`sources` 增「Wikipedia — Atari 800XL」一行（母包无此行）；`authors` 改为本卡；`components` 里 CPU 由 `6502` 更名 `6502C`，并补 `ram`（64KB）。
  - `annotations/annotations.json`：`membrane_keyboard` → `full_stroke_keyboard`；端口注解由母包「四控制器接口」改为 `two_controller_ports`；role 文本保持干净，不得出现「需核实」（R-060）。
  - `encyclopedia.md`：≥2500 汉字重写机位（1983 年、雅达利冲击、与 600XL 高低搭配），规格表逐行换 64KB / 6502C / PBI / 双口，引用沿用家族证据段（已统一为 S139/S140）。
  - `THIRD_PARTY.md`：沿用三件套 + 红线段结构，第三方行改本包访问日并补 800XL 专属来源行，红线段关键词仍用口径 A（不下载/不随附/用户自备）。
  - `MESHES.md`：尺寸依据由母包「约 40×30×10 cm、四控制器接口」改为「约 34×20×6 cm、两个手柄口 + PBI」（一律标「需核实」），资料来源写家族研究卡（已统一为 S139）。
- **母包特征清单（禁止照搬）**：四控制器接口、1979 年发布、40×30×10 cm 机身、`6502`（非 C 版）——这四项是 800 与 800XL 的分水岭，派生后必须在上述五处全部改写干净。
- **`emulator=none` 配套写法沿用 §1.6.2**：`media_hint=cartridge`、`bios_required=true`、`bios_guide_url` 写「需自备 Atari OS ROM 与卡带镜像，本包不随附」占位串。
- **`runtime.input_map` 枚举待核（本轮实盘发现）**：800XL 除 v6 §1.2 列出的 7 键外，还落了 `start` / `option` / `joy_x` / `joy_y` / `joy_fire`；validate 未报错说明现行校验不卡该枚举。README 交接时如实登记，**是否收窄枚举以 02 规范裁定为准**，不得自行删键。
- **验收基线**：368-B atari-800xl `validate.py` **78 PASS / 0 FAIL**（R-042 三角面 12、R-090 网格节点名、R-060 标注无「需核实」全过）。
- **README 交接写法**：在来源段并列「派生母包路径 + 共享研究卡 + 机型差异清单」，供下位作者一眼核对，不要只写一句「见 meta.json」。

#### 1.6.5 手机功能机内容包派生 README 要点（v8 新增：373-B Nokia 5110 落地）

适用于 `category=phone` 的功能机新包从同族已产包**整包派生**（373-B `nokia-5110` ← `nokia-3310`）。方法与 §1.6.4 同源（沿用文件名/节点名、只改身份与文案），但手机包有自己**固定的运行时口径**与**卖点雷区**，必须按本节单独登记，不得套用电脑五件套口径。

- **装配结构：6 件 glTF + `whole` 汇总，不是电脑五件套**。落地件名为 `case` / `keypad` / `display` / `motherboard` / `battery` / `antenna`，`meta.assemblies[]` 外层 `whole` 无 `mesh_ref`（只做汇总与标注挂载），与母包 3310 逐件对应；`components[]` 沿用 `front_cover` / `back_cover` / `xpresson_shell` / `key_matrix` / `nav_keys` / `power_key` / `lcd_panel` / `backlight` / `baseband_chip` / `rf_chip` / `sim_slot` / `buzzer` / `memory` / `battery_cell` / `charge_contact` / `antenna_element` 共 16 个。**不得新增第七件、不得改节点名**（R-090 / MR-01）。373 批次登记卡把该包写作「五件套」，是概称，实盘为 6 件，交接以实盘为准。
- **固定运行时口径（8110 / 3310 / 5110 三包一致）**：`meta.category=phone`；`runtime.media_hint=firmware`（功能机固件，不是 `tape`/`cartridge`）；`output_sinks` 固定两路——`handheld_lcd`（video / mono）+ `speaker`（audio / pcm16）；`runtime.emulator="none"`（无成熟专用模拟器，演示向）；`bios_required=false`、`bios_guide_url=null`。**注意**：这与 §1.6.2 电脑包 `emulator=none` 时 `bios_required=true` + 占位串的写法不同，手机先例是 `false`+`null`，红线段仍必须写（见下）。
- **`input_map` 7 键（手机包专用键名）**：`power` / `up` / `down` / `left` / `right` / `enter` / `clear`，值依次 `KEY_POWER` / `KEY_UP` / `KEY_DOWN` / `KEY_LEFT` / `KEY_RIGHT` / `KEY_ENTER` / `KEY_ESCAPE`（`clear` 映射 `KEY_ESCAPE`）。这套键名**不是** §1.2 的 7 键枚举（`power`/`reset`/`enter`/`escape`/`space`/`ctrl`/`alt`），是手机先例实盘键名，validate 未卡；README 须并列两套口径说明差异，**不得自行删键或改名**。口径卡 `hall-phone/15_Nokia5110产包口径卡.md` 写「input_map 8 动作」，实盘为 7 键（无独立拨号/挂断键），以实盘为准。
- **机型差异必须在五处逐处改写**（照搬母包即史实错误；5110 与 3310 的分水岭是 **1998 / Xpress-on / 单色 84×48 / 无 Snake**）：
  - `meta.json`：`era` 2000→**1998**；`id` / `name` / `intro`（zh/en 同步）/ `description` 整段改写为「Xpress-on 可换彩壳、单色 LCD 84×48、九键输入、SMS、可拆电池」，并写清它是 3210/3310 国民机谱系的**前奏**；`sources` 首行换「Wikipedia — Nokia 5110」，保留 Nokia、SMS 两行，访问日写派生当日（373-B 为 2026-12-08）；`authors` 写本卡（`TASK-373-B 生产`）。
  - `annotations/annotations.json`：flow 条目换成 `xpresson_fashion` / `xpresson_covers` / `predecessor_3310` / `monochrome_lcd` / `removable_battery` / `nokia_golden`；母包以「贪吃蛇 II」为核心的 flow 必须整条替换或删除，**不得留 Snake 字样**；role 文本保持无「需核实」（R-060）。
  - `encyclopedia.md`：≥2500 汉字整篇重写机位（1998 年 GSM 铺开、诺基亚超越摩托罗拉、5110 与 6110/3210/3310 谱系），招牌写 Xpress-on 与「手机个性化」，**不写贪吃蛇**；373-B 实测 **2,615 汉字**。
  - `THIRD_PARTY.md`：三行 Wikipedia（Nokia 5110 / Nokia / SMS）获取日 2026-12-08；红线段把母包「贪吃蛇 II 可玩建议」改为「Xpress-on 换壳互动 + GSM 短信演示」；模拟器行保留「MAME 手持等候选许可【需核实】、`runtime.emulator="none"`、槽位 reserved 预留、不下二进制」。
  - `assemblies/MESHES.md`：尺寸依据由 3310「约 113×48×22 mm」改为 5110「约 48 mm 宽 × 132 mm 长 × 31 mm 厚」（标「需核实」），资料来源换「Wikipedia — Nokia 5110」，文件名与 node 名列不动。
- **无 Snake 是硬判据**：5110 的史实卖点只有 Xpress-on、单色 84×48、九键、可拆电池；母包的「贪吃蛇 II / 销量约 1.26 亿 / 耐摔」三项全部不得出现在本包。验收时对整包 grep `贪吃蛇|Snake|1\.26` 三词应 **0 命中**（373-B 实盘：encyclopedia 0 命中）。
- **证据段按厅独立编号，跨厅不可照搬**：hall-phone 索引中 **S141 = Wikipedia — Nokia 5110**、S142 = CHM — Nokia；与 hall-personal-batch2 的 S139/S140（Atari 家族）不是同一套。v7 §1.6.4 的 S139 只对 800XL 成立，手机包一律回 hall-phone 索引对账（`hall-phone/05_证据包索引.md`）。
- **验收基线**：373-B nokia-5110 `validate.py` **84 PASS / 0 FAIL**（R-089 `era=1998`、R-090 节点名、R-060 标注无「需核实」全过，2026-12-08 复跑）；百科 2,615 汉字。
- **常见坑**：只改 `id`/`era` 就交付（`intro` 与 role 仍写 3310）；保留 Snake 或「游戏画面」「游戏运算」类文案；`input_map` 照抄 3310 却改键值；`sources` 沿用 3310 的 Wikipedia 行与 2026-11-08 日期；MESHES 尺寸仍写 113×48×22；把手机包硬套 `case`/`keyboard`/`cartridge_slot`/`motherboard`/`ports` 五件套命名。

---

#### 1.6.6 便携一体机（luggable）内容包派生 README 要点（v9 新增：378-B osborne-1 落地）

**适用**：`category=personal-computer`、内置 CRT + 折叠键盘 + 双软驱、可合盖提走的便携一体机（luggable）。与 §1.6.5 手机包的区别：手机是「一块屏 + 键盘」，便携一体机是「一个箱子里装四个部件」，因此装配数与元件数都更大，且必须表达「折叠机构」。

**骨架（7 装配 + N 元件，元件数按机型定）**：

| 装配 id | 名称 | 是否带 `mesh_ref` | 说明 |
|---|---|---|---|
| `whole` | 整机 | 否（仅汇总） | `children` 列全部 6 件；`annotations` 同时挂 role 与全部 flow（防孤儿） |
| `case` | 箱体（含提手） | 是 | 便携性的物证：主壳 + 提手 + 线缆收纳 |
| `crt` | 内置 CRT | 是 | 显示部件；`surface=internal_crt`，`format=text` |
| `keyboard` | 折叠键盘 | 是 | 必须含「折叠铰链」元件，否则丢掉形态特征 |
| `floppy_drives` | 双软驱 | 是 | A/B 两驱分别立元件，讲「系统盘 + 数据盘」工作流 |
| `motherboard` | 主板 | 是 | CPU / 内存 / ROM / 串并口 |
| `power_supply` | 电源 | 是 | 变压器 + 电源开关；「机内电源」是 luggable 与台式机的关键差别 |

**固定运行时口径（照抄，不改）**：`emulator="none"`（无专用模拟器）、`media_hint="floppy"`、`output_sinks=[internal_crt_0(text), speaker_0(pcm16)]`、`bios_required=false`、`bios_guide_url=null`。

**`input_map` 建议 11 键**：`power` / `enter` / `escape` / `backspace` / `up` / `down` / `left` / `right` / `drive_a_select`（KEY_A）/ `drive_b_select`（KEY_B）/ `reset`。`drive_a_select` / `drive_b_select` 是 luggable 特有动作，用于演示双盘切换。

**五处机型差异必须改写（照 §1.6.4 惯性）**：

1. `meta`：`era`（Osborne 1 = 1981）、`manufacturer`（Osborne Computer）、`category`（personal-computer）、`description`（Z80/CP/M/双软驱/5 英寸 CRT/折叠键盘/约 24 磅）、`sources`（Wikipedia — Osborne 1 / Osborne Computer Corporation / CP/M）；
2. `annotations`：flow ≥10 条，必须覆盖「首台便携电脑」「CP/M 与捆绑软件」「便携形态」「双软驱工作流」「字符界面」「奥斯本效应」「捆绑策略」「价格定位」「接口扩展」「Z80 与 CP/M」；role 每条含「在整机」；
3. `encyclopedia`：≥2500 汉字，含「奥斯本效应」独立一节（这是本机型最强的叙事点，不可省）；
4. `THIRD_PARTY`：日期为产包日；红线段用口径 A 严格句（不下载、不随附、不内置 + 用户自备）；
5. `assemblies/MESHES.md`：占位盒阶段写「未来目标外观 + 尺寸依据 + 资料来源」三列，尺寸一律标「需核实」。

**遗留常见坑**：①把「整机」也算成一件 glTF（错：6 装配带 `mesh_ref`，`whole` 不带）；②漏掉折叠铰链元件，导致「可折叠」这一核心特征在拆解层消失；③把 `media_hint` 写成 `disk`（应为 `floppy`）；④在 role/flow 里写「需核实」（R-060 FAIL）；⑤只写「便携计算机」而不写「首台商业成功的」，丢掉分段意义。

**验收基线（378-B）**：validate 84 PASS / 0 FAIL；百科 2,988 汉字；annotations 34 条（24 role + 10 flow）；6 个 glTF 各 8 顶点 / 12 三角面（占位盒阶段）。

## 二、THIRD_PARTY 三件套 + 红线段（红线段必填，优先口径 A）

**三件套** = ①原创资产声明 ②引用来源登记表 ③红线声明。缺任何一件语义即不完整；**整份文件缺失直接 R-050 FAIL**。

### 2.1 件① 原创资产声明

开头固定一段：

> 本包全部网格资产（`assemblies/*.gltf` 或 `meshes/*.gltf`）为**原创占位盒**（或原创真实网格），不包含任何第三方二进制资产。

### 2.2 件② 引用来源登记表

许可分档六档（清册口径，与 `meta.sources` 四档不同）：

| 分档 | 适用 | 是否需 URL + 日期 |
|---|---|---|
| `原创` | 自产几何、文案、配置 | 否 |
| `GPL` | 模拟器源码/驱动资料 | 是 |
| `CC` | Wikipedia 等 CC 授权页面 | 是 |
| `licensed` | 明确授权但非开源 | 是 |
| `visual_reference_only` | 仅看图/看手册，不入库不贴图 | 是 |
| `需核实` | 许可表述存疑 | 是 |

三列硬要求：分档、URL、`YYYY-MM-DD` 访问日期。

> **v5 新增（358-F/358-B 落地口径）**：转产真实网格后，须在件②登记表中**增行**登记每个 glTF，许可分档写 **`原创`**，来源 URL 写「（03 线自制）」，日期写转产日期；原有参考条目（Wikipedia / bitsavers / CHM / SIMH 等）**保持不变**。358-F pdp11 增 5 行（console / cpu_cabinet / disk_rk05 / tape_tu10 / unibus_rack）。R-091 的 `ORIGINAL_TIERS` 含「原创/自产/original/original_work」，「原创」档免 URL/日期硬校验，但仍建议登记日期。落地表统一 6 列：`资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明`（「资产」为 Wikipedia 页面 / 手册 / 模拟器 / `<file>.gltf` 等条目名）。

### 2.3 件③ 红线段（ROM / BIOS / 固件不下载）——必填，优先口径 A

无论机型有没有 ROM 依赖，**THIRD_PARTY.md 都必须出现红线段**。

**口径 A（推荐，严格关键词）**写法：

```markdown
## 声明
- 本包未包含任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为原创。
- 上表第三方条目仅作清单级引用（文字转述 + 出处），**未下载、未随附、用户自备**任何受版权保护的图片、文本全文或二进制。
- **ROM/系统红线**：<机型> 的 <ROM/BIOS> 属受版权保护固件，本包**未下载、未随附、用户自备**任何 ROM、BIOS、固件或磁盘/纸带镜像；真跑所需 ROM 由使用者自备并自行确认授权。
- **模拟器红线**：模拟器二进制不入库，仅登记许可与官网地址。
```

**口径 B（可接受但不推荐）**：将「未下载、未随附、用户自备」替换为「未下载」。353-K 显示 25/34 包使用口径 B，语义合规但表述不统一，新产包应优先使用口径 A。

### 2.4 转产包 THIRD_PARTY 原创行滚动口径（v7 新增：368-F data-general-nova 落地）

适用于「已过闸包把占位盒整批换成真实网格」的二次改写（v5 注只给了首轮增行，未给滚动核对口径）。368-F 的落地基线：

- **6 个 glTF 同名覆盖（G5）**：`chassis` / `front_panel` / `cpu_board` / `memory_backplane` / `power_supply` / `io_interface` 六件，文件名、`mesh_ref`、根节点 `name` 三者不变，每件 16 顶点 / 24 三角面（主体盒 + 细节盒），base64 内嵌；遵守 §1.6.1 同名覆盖口径，不新增节点、不改 `meta.assemblies[].id`。
- **逐件增「原创」行，不做合计行**：件②登记表每 glTF 一行，共 6 行，形如 `| chassis.gltf | 原创网格 | 原创 | （03 线自制） | 2026-12-08 | 368-F 转产，16 顶点/24 三角面，无第三方资产 |`。写成「6 个 glTF 原创」一行合计即不合规——登记表要求逐资产可追溯。
- **日期写转产日**：6 行统一填转产当天（368-F 为 2026-12-08）；**不得沿用原包访问日**（该包原第三方行为 2026-11-11），也不得留空。
- **原有第三方行一字不动**：Open SIMH / Wikipedia — Data General Nova / Wikipedia — Data General / CHM 四行的分档、URL、日期、说明全部保持原样，只在其后追加 6 行原创行；验收时以 diff 只有「+6 行」为合格判据，出现 `-行` 即视为改动了母本清册。
- **件①声明与红线段同步改写**：件①由「原创占位盒」改为「原创真实网格（16 顶点 / 24 三角面），于 368-F 从占位盒替换而来」；红线段口径 A 关键词（未下载/未随附/用户自备）逐条保留，并补一句模拟器槽位说明（`runtime.emulator` 仅字符串预留、不携带二进制）。
- **MESHES.md 与 transform 同步**：六件 `transform` 按真实尺寸重排（机箱落地 y=+0.14、前面板 z=+0.26、内存背板 z=−0.18、电源 z=−0.36、CPU 板 x=+0.32 拔出示意、I/O 接口 x=−0.32 外设分离示意），MESHES.md 用四要素表（网格构成 / 近似尺寸 / 三角面 / 资料来源）逐件对应，尺寸标「需核实」。
- **复验口径**：`model_check.py` MR-01~04 全过（三角面 24 ≤ 20000、无贴图、无扩展）；AABB 拾取变化交 01 线复验，03 线不触碰 01 线文件。
- **验收基线**：368-F data-general-nova `validate.py` **84 PASS / 0 FAIL**、`model_check.py` MR-01~04 全过。
- **常见坑**：件①仍写「占位盒」；6 行写成 1 行合计；日期沿用旧包；顺手「理顺」了第三方行措辞导致原行被改；MESHES.md 未同步新尺寸。

### 2.5 转产包 THIRD_PARTY 原创行滚动口径（第二批，v8 新增：373-F hp-2100 落地）

适用于**已含原创行**的包再次转产（第二批滚动）。与 §2.4 的首轮转产相比，多三道核对：原行计数、重复增行、署名惯例。373-F 的落地基线：

- **6 个 glTF 同名覆盖**：`chassis` / `front_panel` / `cpu_board` / `memory` / `power_supply` / `io_interface` 六件（注意 hp-2100 是 `memory` 而非 Nova 的 `memory_backplane`，**以本包 `meta.assemblies[].id` 为准，不得照抄他包节点名**）；文件名、`mesh_ref`、根节点 `name` 三者不变，每件 16 顶点 / 24 三角面（主体盒 + 细节盒），base64 内嵌；不新增节点、不改 `meta.assemblies[].id`。
- **逐件增「原创」行，一行一件**：件②登记表共 6 行，形如 `| chassis.gltf | 原创网格 | 原创 | （03 线自制） | 2026-12-08 | 373-F 转产，16 顶点/24 三角面，无第三方资产 |`。不要写合计行，也不要重复增行——滚动前先数一遍已有原创行（hp-2100 转产前为 0 行）。
- **原 4 条第三方行一字不动**：Open SIMH HP 2100（licensed）、Wikipedia — HP 2100（cc）、Wikipedia — HP 2116A（cc）、Computer History Museum — HP 2100（visual_reference_only）四行，分档 / URL / 日期（均 2026-11-13）/ 说明全部保持原样，只在末尾追加 6 行；**diff 判据 = 只有「+6 行」，出现 `-行` 即视为改动母本清册**。
- **日期写转产日**：新增 6 行统一 2026-12-08；原 4 行仍为 2026-11-13，不得统一改成新日期。
- **转产不改 `meta.authors`（既有署名惯例）**：hp-2100 经 373-F 转产后 `meta.authors` 仍为 `TASK-188-A 生产`——**转产只改资产与清册说明，不改署名**；如需标注转产，写进 THIRD_PARTY 件①/说明列、MESHES.md 标题与 README 交接段，不要动 `meta.authors`。
- **件①与红线段同步改写**：件①由「原创占位盒」改为「原创真实网格（16 顶点 / 24 三角面），于 373-F 从占位盒替换而来」；红线段口径 A 三词（未下载/未随附/用户自备）保留，并补「`runtime.emulator="simh-hp2100"` 仅为槽位预留字符串，本包不携带 SIMH 二进制」「原创网格可自由使用与再分发，标注来源为 03 线原创」两句。
- **MESHES.md 改写为真实网格说明 + 装配布局**：标题由「占位网格说明」改为「真实网格说明」；四要素表（网格构成 / 近似尺寸 / 三角面 / 资料来源）逐件写，尺寸标「需核实」，资料来源写研究卡（hp-2100 为 `[S101]`，即 `docs/research/hall-mainframe/10_HP2100.md`）；装配布局与 `transform` 逐条对应：chassis 落地 y=+0.14、front_panel z=+0.26、memory z=−0.18、power_supply z=−0.36、cpu_board x=+0.32 拔出示意、io_interface x=−0.32 / z=+0.20 外设分离。
- **复验口径**：`model_check.py` MR-01~04 全过（2026-12-08 实跑：6 网格 **FAIL 0 / WARN 0**，三角面 24 ≤ 20000、无贴图、无扩展）；`validate.py` **84 PASS / 0 FAIL**；AABB 拾取变化交 01 线复验。
- **模拟器接线缺口（本批实盘，必须交接）**：hp-2100 `runtime.emulator="simh-hp2100"`，但 01 线 `01/gw/gateway.py` 的 `EMULATORS` 仅注册 fake / simh-pdp8 / stella / mame-apple2 / simh-altair-8800 / simh-nova，**未见 `simh-hp2100`**——与 353-P 同类缺口，validate 不卡。README 交接须标「后端未注册」，由 02 线裁定补注册或改 `none`，03 线不得自行改 `runtime.json`。
- **验收基线**：373-F hp-2100 `validate.py` 84 PASS / 0 FAIL、`model_check.py` 6 网格 MR-01~04 全过（FAIL 0 / WARN 0）。
- **常见坑**：把第二批写成「首轮转产」；未数原行就追加导致重复；把原 4 行日期一并改成转产日；顺手改 `meta.authors`；MESHES 标题仍写「占位网格说明」；照抄 Nova 的 `memory_backplane` 节点名。

---

### 2.6 转产包 THIRD_PARTY 原创行滚动口径（第三批，v9 新增：378-F vax11 落地）

**与前两批的差别**（累积三代口径，逐批收窄）：

| 批 | 包 | 网格数 vs 装配数 | 原件第三方行 | 增行数 | 原件字节 → 转产后 |
|---|---|---|---|---|---|
| 第一批（v7 §2.4，368-F） | data-general-nova | 6 = 6（无 `whole` 网格） | 4 | +6 | 转产后 3009（转产前值未在本卡实扫） |
| 第二批（v8 §2.5，373-F） | hp-2100 | 6 = 6 | 4 | +6 | 1886 → 2937 |
| **第三批（本版 §2.6，378-F）** | **vax11** | **5 件 + `whole` 无网格（装配 6）** | **4** | **+5** | **1507 → 2542** |

**第三批的三条新口径**：

1. **装配数 ≠ glTF 数**时，原创行数按 **glTF 数**计，不按装配数计。vax11 有 6 个装配（`whole` / `console` / `cpu_cabinet` / `tape_tu78` / `disk_ra81` / `unibus_light_panel`），但 `whole` 不带 `mesh_ref`，故原创行 = **5 行**。判据：`meta.assemblies[].mesh_ref` 非空的项数。
2. **`MESHES.md` 标题改名 + 装配布局节必须与 `transform` 逐条对应**。vax11 的 5 件在 `meta` 中分别位于 `y=+0.2 / 原点 / x=+1.3 / x=−1.3 / y=+0.4`，MESHES 必须写出这 5 条位置关系（操作台前方、机柜原点、磁带机右侧、磁盘组左侧、灯板悬上），否则后续作者会误以为全在原点。
3. **`THIRD_PARTY` 件①声明要同时改两处**：文首导语（「本包全部网格资产为原创占位盒」→「为原创真实网格」）与声明首条（8 顶点/12 三角面 → 16 顶点/24 三角面，主体盒 + 细节盒）。只改一处会造成「表里不一」，`R-091` 不 FAIL，但人读会误解。

**复验命令（按件跑，不按包跑）**：`budget_check.py` 只接受单个 glTF，逐件跑才能看到「顶点 16 / 三角面 24（精确）」；`model_check.py` 按包跑 MR-01~04；`validate.py` 按包跑，期望条数不因转产变化（vax11 前后同为 78 条）。

**验收基线（378-F）**：validate 78 PASS / 0 FAIL；model_check 5 网格 MR-01~04 全过；budget_check 5 件均 16 顶点 / 24 三角面；THIRD_PARTY 9 行（4 第三方 + 5 原创），2542 字节。

## 三、annotations 无孤儿（以 validate.py 为权威）

### 3.1 判定口径

| 方向 | 含义 | 校验状态 |
|---|---|---|
| 引用 → 定义 | `meta.json` 里出现的每个 annotation id 都能在 `annotations.json` 找到定义 | R-018 硬校验，缺定义 FAIL |
| 定义 → 引用 | `annotations.json` 里定义的每个 id 都被引用 | **以 validate.py 内置规则为权威判定**（353-L 口径） |

### 3.2 权威校验命令

```powershell
python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>
# 期望：FAIL 0，孤儿数 0（以 validate.py 输出为准）
```

自定义孤儿扫描脚本（如 `_scan_orphans.py`）的「定义未被引用」统计**仅供参考**，不作为 FAIL 依据——validate.py 的孤儿判定逻辑可能允许某些可选标注存在。

---

## 四、encyclopedia 汉字基准：≥2500

- `encyclopedia.md` 正文**≥2500 汉字**，建议写到 2,600 左右留余量。
- 统计口径：正则 `[\u4e00-\u9fff]` 统计，标点、拉丁字母、数字、代码块不计。
- 「需核实」只能出现在 encyclopedia.md，不得出现在 annotations role/flow 文本（R-060）。

---

## 五、验收命令示例

```powershell
# 1) 单包结构与文案校验
python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>
# 期望：PASS N，FAIL 0

# 2) 01 线日检
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
# 期望：全 PASS、rc=0

# 3) 01 线目录入库闸门
py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate
# 期望：闸门通过、rc=0

# 4) 模型检查
python D:\work\02\repo\tools\validate\model_check.py D:\work\03\repo\content\<device-id>
# 期望：MR-01~04 PASS
```

---

## 六、交接自检清单

- [ ] `meta.id` 与目录名一致，kebab-case
- [ ] `era` 为整数且 `verify` 标记正确，无 null / estimated
- [ ] `sources` 每条有 URL、四档 license、`YYYY-MM-DD`
- [ ] `runtime.emulator` 与 gateway.py EMULATORS 注册一致（不一致标缺口，353-P 口径）
- [ ] `runtime.media_hint` 在 7 值枚举内（`cassette`→`tape`）
- [ ] `runtime.output_sinks[].surface` 在 6 值枚举内（`screen` 非法）
- [ ] `runtime.input_map` 键在 7 键枚举内，值用 `KEY_*`
- [ ] annotations role 文本不含「需核实」（R-060）
- [ ] `validate.py` FAIL 0，孤儿 0（以 validate.py 为准）
- [ ] **`encyclopedia.md` ≥2500 汉字（建议 ≥2600）**
- [ ] **`THIRD_PARTY.md` 三件套齐全，红线段必填，优先口径 A 关键词**
- [ ] 四条验收命令全绿，退出码均为 0
- [ ] README 内无未替换的 `<device-id>` 占位
- [ ] **（v5）转产真实网格后：每个 glTF 已在 THIRD_PARTY 增行登记「原创」；MESHES.md 已改写为真实网格说明；transform 已按真实外形重排**
- [ ] **（v6）五件套/多件套产包：研究卡共用已注明；机型差异落 description/annotations；`emulator=none` 时 `bios_guide_url` 写占位串**
- [ ] **（v6）多件套转产真实网格：MESHES.md 四要素表 + 装配布局与 transform 对应；THIRD_PARTY 逐 glTF 增行「原创」；model_check MR-01~04 全过**
- [ ] **（v7）派生包：派生母包、共享研究卡、机型差异清单已在 README 来源段写清；母包特征（接口数 / 年份 / 尺寸 / CPU 型号）无残留**
- [ ] **（v7）转产包：THIRD_PARTY 原创行数 = glTF 数，日期为转产日，原第三方行 diff 为 0 行改动**
- [ ] **（v8）手机包：6 件 glTF + `whole`；`media_hint=firmware`、sinks=`handheld_lcd`+`speaker`、`emulator=none`、`bios_required=false`、`input_map` 7 键（power/up/down/left/right/enter/clear）；母包 Snake / 销量 / 耐摔卖点已清**
- [ ] **（v8）转产包：原创行数 = glTF 数（6），日期为转产日，原第三方行 0 改动，`meta.authors` 保持原署名未改**
- [ ] **（v9）便携包：7 装配（`whole` + 6 件），`whole` 不带 `mesh_ref`；`media_hint=floppy`、sinks=`internal_crt`+`speaker`、`input_map` 11 键；折叠铰链元件存在；「奥斯本效应」在百科中独立成节**
- [ ] **（v9）转产包：原创行数 = `mesh_ref` 非空的装配数（vax11 为 5），MESHES 装配布局与 `transform` 逐条对应，件①声明两处（导语 + 首条）均已改写**

---

## 七、交付前检查清单（v7 新增，v8 扩为五档）

§六 是字段级自检，本节是**按交付类型分档的放行闸**：先对号入座，再逐项打勾，任何一项空白即不许交付。

### 7.1 模板 / 文档类交付（如 368-Q 本模板）

- [ ] 新版全文包含上一版原文，未删改既有节（差异只应为新增段落 + 版本号/标题更新）
- [ ] 文首注明承接母本路径与本轮新增口径条数
- [ ] §0 有本轮「上一版→本版」变更点表，逐行含「变更项 / 旧口径 / 新口径 / 来源」
- [ ] 文中举例的包路径、文件名、节点名与实盘一致（逐条 `Get-ChildItem` 核对，不凭记忆）
- [ ] 引用的验收数字（PASS/FAIL、MR 编号）有明确来源轮次，未取得实跑证据的标「据交接记录」或「需核实」
- [ ] 全文无未替换占位；只写 `docs/`，未产包、未改 content、未动 jsonl、未跑 git

### 7.2 同族派生新产包（如 368-B atari-800xl）

- [ ] 五件套文件名 / 根节点名 / `mesh_ref` 与母包逐一对应，无新增件、无改名
- [ ] 研究卡沿用同族条目，README 来源段注明「派生母包 + 共享研究卡」
- [ ] 机型差异五处改写齐全：`meta`（年份/描述/来源/authors/组件）、`annotations`（键盘/端口注解）、`encyclopedia`（规格表逐行）、`THIRD_PARTY`（来源行与日期）、`MESHES`（尺寸与资料来源）
- [ ] 母包特征无残留（如 Atari 800 的四控制器口、1979 年、40×30×10 cm、6502 非 C 版）
- [ ] `encyclopedia.md` ≥2500 汉字；role/flow 文本无「需核实」；「需核实」只在 encyclopedia / MESHES
- [ ] `validate.py` FAIL 0（368-B 基线 78 PASS / 0 FAIL）；README 无尖括号残留

### 7.3 占位盒转产包（如 368-F data-general-nova）

- [ ] glTF 数与装配数一致，全部同名覆盖，节点名 = `node_id`
- [ ] THIRD_PARTY 原创行数 = glTF 数，逐件一行，日期为转产日
- [ ] 原第三方行 diff 为 0（只增不改）；件①已由「占位盒」改为「真实网格」；红线段口径 A 完整
- [ ] MESHES.md 四要素表齐全，装配布局与 `meta` 的 `transform` 逐条对应
- [ ] `model_check.py` MR-01~04 全过；`validate.py` FAIL 0（368-F 基线 84 PASS / 0 FAIL）
- [ ] AABB 拾取复验已交 01 线，03 线未改 01 线文件

### 7.4 手机功能机派生包（v8 新增，如 373-B nokia-5110）

- [ ] 6 件 glTF（`case` / `keypad` / `display` / `motherboard` / `battery` / `antenna`）+ `whole` 汇总，节点名与母包逐一对应，无第七件、无改名
- [ ] `category=phone`、`media_hint=firmware`、sinks=`handheld_lcd`+`speaker`、`emulator=none`、`bios_required=false`、`input_map` 7 键（power/up/down/left/right/enter/clear）
- [ ] 五处机型差异改写齐全：`meta`（1998、来源换 Wikipedia — Nokia 5110、authors 本卡）、`annotations`（去 Snake 与游戏类 flow）、`encyclopedia`（重写机位）、`THIRD_PARTY`（日期 2026-12-08 + 换壳/短信红线）、`MESHES`（48×132×31 mm 标「需核实」）
- [ ] 整包 grep `贪吃蛇|Snake|1\.26` 0 命中；若「游戏」字样仅存于 role 文案（不影响 R-060 与史实主链），登记「遗留/未做」而不是当场改包
- [ ] `encyclopedia.md` ≥2500 汉字（373-B 基线 2,615）；role/flow 无「需核实」
- [ ] `validate.py` FAIL 0（373-B 基线 84 PASS / 0 FAIL）；README 无尖括号残留

### 7.5 转产包·原创行滚动第二批（v8 新增，如 373-F hp-2100）

- [ ] glTF 数 = 装配数，全部同名覆盖，节点名 = `node_id`（以本包 `meta` 为准，不照抄他包）
- [ ] 原创行数 = glTF 数（6），逐件一行，无重复、无合计行，日期为转产日 2026-12-08
- [ ] 原第三方行 diff 为 0（只增不改，原行日期保持 2026-11-13）；件①已改写为真实网格；红线段口径 A 完整
- [ ] `meta.authors` 保持原署名（hp-2100 仍为 TASK-188-A），转产信息只写进清册说明与 README
- [ ] MESHES.md 标题为「真实网格说明」，四要素表 + 装配布局与 `transform` 逐条对应
- [ ] `model_check.py` MR-01~04 全过（373-F 基线 6 网格 FAIL 0 / WARN 0）；`validate.py` FAIL 0（基线 84 PASS）
- [ ] `runtime.emulator` 后端未注册时（simh-hp2100）已在交接注明，未自行改 `runtime.json`

> 三档清单共用一条底线：**证据先于结论**——没有实跑输出的 PASS 数字，一律降级为「据交接记录」并在报告「遗留/未做」段登记。（v9 起扩为七档，底线不变。）
### 7.6 便携一体机派生包（v9 新增，如 378-B osborne-1）

- [ ] 7 装配 = `whole` + `case` / `crt` / `keyboard` / `floppy_drives` / `motherboard` / `power_supply`，`whole` 的 `children` 列全部 6 件
- [ ] `category=personal-computer`、`media_hint=floppy`、sinks=`internal_crt`(text) + `speaker`(pcm16)、`emulator=none`、`bios_required=false`、`input_map` 11 键
- [ ] `keyboard` 装配下存在「折叠铰链」类元件（缺此项即形式不成立）
- [ ] `annotations` flow ≥10、role 每条含「在整机」、24+ 条 role（装配 + 元件逐条）；role/flow 无「需核实」
- [ ] `encyclopedia.md` ≥2500 汉字，且「奥斯本效应」独立成节
- [ ] `THIRD_PARTY` 红线段用口径 A 严格句；4 行第三方（Wikipedia ×3 + CHM）三件套齐备
- [ ] `validate.py` FAIL 0（378-B 基线 84 PASS / 0 FAIL）；README 无尖括号残留

### 7.7 转产包·原创行滚动第三批（v9 新增，如 378-F vax11）

- [ ] 原创行数 = `mesh_ref` 非空的装配数（vax11 = 5），逐件一行，日期为转产日 2026-12-09
- [ ] 原第三方行 diff 为 0（4 行保持 2026-11-03）；件①声明**两处**（文首导语 + 声明首条）均已由占位盒改写为真实网格
- [ ] `meta` 的 `transform` 未改动（转产只换网格，不挪位置）；MESHES 的装配布局与 `transform` 逐条对应
- [ ] `budget_check.py` 逐件实读通过（5 件均 16 顶点 / 24 三角面）；`model_check.py` MR-01~04 全过
- [ ] `validate.py` FAIL 0 且条数与转产前一致（vax11 前后同为 78 条）；`meta.authors` 保持原署名

