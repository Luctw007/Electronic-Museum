# 内容包 README 模板 v7

> 03 线 TASK-368-Q 交付。承接 363-Q 的 v6 母本（`docs/内容包README模板_v6.md`），**v6 全文原样保留**（含 v5 与 363-B/363-F 两节，不改一字），本轮在 v6 之上新增两条口径：**同族多型号内容包派生口径**（368-B Atari 800XL，新增 §1.6.4）、**转产包 THIRD_PARTY 原创行滚动口径**（368-F data-general-nova，新增 §2.4），并补 §0 的「v6→v7 变更点」表与 §七「交付前检查清单」。
> 本模板只作文档，**不产包、不修改任何现有包、不动任何 jsonl**；复制到 `content/<device-id>/README.md` 时按实际设备改写尖括号占位，交付前必须确认无尖括号残留。
>
> v6 原说明（保留）：03 线 TASK-363-Q 交付。承接 358-Q 的 v5 母本（`docs/内容包README模板_v5.md`），合入本轮两条新增口径：**五件套占位盒阶段 README 要点**（363-B Atari 400 五件套）、**多件套占位盒转产真实网格 README 说明要点**（363-F altair-8800 六件套）。v5 全文原样保留，本节仅在 v5 之上新增，不动 v5 原文。

## 〇、定位与变更点（v3→v4、v4→v5、v5→v6、v6→v7）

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

---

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

---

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

---

## 七、交付前检查清单（v7 新增）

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

> 三档清单共用一条底线：**证据先于结论**——没有实跑输出的 PASS 数字，一律降级为「据交接记录」并在报告「遗留/未做」段登记。
