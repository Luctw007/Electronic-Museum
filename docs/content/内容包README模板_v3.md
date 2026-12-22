# 内容包 README 模板 v3

> 03 线 TASK-348-Q 交付。承接 343-R 的 v2 母本（`docs/内容包README模板_v2.md`），合入本轮三条新增口径：**THIRD_PARTY 红线段必填**、**annotations 定义→引用无孤儿**、**encyclopedia ≥2500 汉字基准**。
> 本模板只作文档，**不产包、不修改任何现有包、不动任何 jsonl**；复制到 `content/<device-id>/README.md` 时按实际设备改写尖括号占位，交付前必须确认无尖括号残留。

## 〇、定位与 v2→v3 变更点

README 是**作者交接文档**：说明这个包由哪些文件构成、每个字段写什么、怎么验、哪些事不能做。校验器 `validate.py` 只读 `meta.json` / `runtime.json` / `THIRD_PARTY.md` / `annotations/annotations.json`（见脚本 docstring），**不校验 README**，所以 README 写错不会直接 FAIL，但会误导下一位作者——真正的硬闸门永远是第五节的验收命令。

| 变更项 | v2 状态 | v3 口径 | 来源 |
|---|---|---|---|
| THIRD_PARTY 红线段 | 建议保留 | **必填**，无 ROM 依赖也必须显式声明 | 343-M：edvac 缺红线段 |
| annotations | 只要求「引用→定义」存在 | 追加「定义→引用」无孤儿要求（flow 重点） | 343-L：5 包 38 条 flow 孤儿 |
| encyclopedia 字数 | 写「≥2500 汉字」 | 写明统计口径与不达标整改结论（eniac 2,289） | 343-L：eniac 差 211 字 |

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
| `meta.id` | kebab-case，与目录名严格一致，如 `pdp8`、`apple-ii` | 大写、下划线、与目录名不符直接 FAIL（R-020） |
| `meta.name.zh` / `name.en` | 中文名放 zh，英文原名放 en | 纯字符串旧结构触发 localized 回退警告（R-087） |
| `meta.spec_version` | 固定 `"0.2"` | 写 `0.1` 或 `0.2.1` 均 FAIL（R-071） |
| `meta.version` | 三段 semver，如 `1.0.0` | `1.0`、`v1.0.0` 不合法 |
| `meta.engine_min_version` | 与目标引擎对齐，如 `0.1.0` | 缺字段直接 FAIL |
| `meta.precision_level` | `L1`–`L4`，静态模型一般 `L2` | 写数字或小写 FAIL |
| `meta.era` | **整数年份**，`1880 ≤ era ≤ 当年+1` | **不得 null、不得 estimated**；估计值同时置 `verify: true`（见 `docs/catalog/年代字段回填规范_v1.md` 第三节） |
| `meta.manufacturer` | 官方厂商名，保留原文大小写 | 中文厂商名不塞这里，放 description |
| `meta.category` | 与目录登记同一词表，如 `personal-computer` | 自造词会导致目录对不齐 |
| `meta.description` / `intro` | description 一句话；intro 建议 zh/en 双语 | intro 只有 zh 会触发回退警告 |
| `meta.sources[]` | 每项必带 `type` / `title` / `url`（http/https）/ `license` / `accessed_at`（`YYYY-MM-DD`） | `license` 只认 `public_domain` / `cc` / `licensed` / `visual_reference_only` 四档（R-053） |
| `assemblies[]` / `components[]` | 每项必须有 `annotations` 数组（可为空数组，但定义须全部被引用，见第三节） | id 小写蛇形；`mesh_ref` 路径必须真实存在（R-016） |

`meta.sources` 单条样例：

```json
{
  "type": "documentation",
  "title": "Wikipedia — Commodore VIC-20",
  "url": "https://en.wikipedia.org/wiki/Commodore_VIC-20",
  "license": "cc",
  "accessed_at": "2026-11-05"
}
```

### 1.2 runtime.json

| 字段 | 填写要点 |
|---|---|
| `emulator` | 已接线后端 id（如 `simh-pdp8` / `mame`）；未接线写 `"none"`（示例：`content/vic20/runtime.json`） |
| `version` / `system` | 模拟器或包版本字符串；`system` 为后端可识别的系统名 |
| `media_hint` | 枚举：`none` / `cartridge` / `disk` / `firmware` / `tape` / `cd_rom` / `floppy` |
| `bios_required` | 布尔；需要 ROM/BIOS 的机型必须 `true`，并填 `bios_guide_url` |
| `bios_guide_url` | 合规引导页 URL；`bios_required=false` 时可 `null`，但 THIRD_PARTY 红线段仍要写 |
| `output_sinks[]` | `surface` 只能取 `internal_crt` / `external_crt` / `terminal` / `led` / `handheld_lcd` / `speaker` / `crt_display` / `indicator_lamps`（R-084） |
| `input_map` | **一律对象格式 `{ "map": ..., "key": ... }`**；map 取 `keyboard` / `mouse` / `joystick`；键名 `KEY_[A-Z0-9_]+` 或 `axis_x` / `btn0`（R-086） |

要点：`input_map` 的键是设备逻辑动作（如 `load_addr` / `exam` / `dep` / `start`），键位只是建议值；`output_sinks` 必须在 annotations 中有对应 `surface` 说明，二者闭环（R-085）。

### 1.3 annotations/annotations.json

- 结构为 `{ "annotations": [ { "id", "type", "target", "text" } ] }`，`type` 取 `role` / `flow` / `anim`。
- 覆盖要求：每个装配体至少一条 `*_role`；关键流程用 `*_flow`（如 `million_seller`、`builtin_basic`）；需要演示动作才写 `*_anim`。
- `target` 必须指向真实存在的 assembly / component / node（R-015），`id` 全局唯一。
- `anim` 的 timeline 结构合法（R-080）、总时长不超 L2 的 180 秒预算（R-081）、C4 逐镜头 caption（R-082）、caption 内不得出现「需核实/待定/TBD」（R-083）。
- **本轮新增：定义 id 必须全部被 `meta.json` 的 `"annotations": [...]` 引用**，详见第三节。

### 1.4 encyclopedia.md（C1 百科卡）

- 字数：**≥2500 汉字**，统计口径与整改结论见第四节。
- 建议章节顺序：一句话总结 → 它是什么 → 技术档案 → 历史背景 → 为什么重要 → 深度解读一~N → 可以这样玩 → 在展厅里怎么看它 → 术语小词典 → 关键参数 → 参考来源。
- 史实句、参数、尺寸必须追到 `meta.sources` 或标「需核实」；结尾「参考来源」与 `THIRD_PARTY.md` 呼应，不另起编号体系。
- 标杆样例：`content/vic20/encyclopedia.md`（2,609 汉字，八个章节齐备）。

### 1.5 THIRD_PARTY.md

三件套与红线段写法见第二节，此处不重复。

### 1.6 assemblies/（或 meshes/）

| 线 | 目录约定 | 说明 |
|---|---|---|
| 02 线 | `assemblies/*.gltf` | 当前 schema 与 `mesh_ref` 写法主流 |
| 05 线 | `meshes/*.gltf` | 见 `apple-ii/meta.json` 的 `mesh_ref: "meshes/case.gltf"` |

- 两种目录都能被 `mesh_ref` 引用，**关键是路径真实存在**（R-016）。
- glTF 节点名必须等于 `node_id`（小写蛇形，如 `core_memory_rack`），否则 R-090 FAIL。
- 占位阶段用原创单位盒（8 顶点 / 12 三角面），并在 `assemblies/MESHES.md` 或 README 记录真实尺寸依据与「需核实」项。

---

## 二、THIRD_PARTY 三件套 + 红线段（红线段必填）

**三件套** = ①原创资产声明 ②引用来源登记表 ③红线声明。缺任何一件语义即不完整；**整份文件缺失直接 R-050 FAIL**（另有 R-091 专查三件套结构）。

### 2.1 件① 原创资产声明

开头固定一段：

> 本包全部网格资产（`assemblies/*.gltf` 或 `meshes/*.gltf`）为**原创占位盒**，不包含任何第三方二进制资产。

校验器对 `原创 / 自产 / original` 行**豁免** URL 与日期检查（R-051 逻辑），因此原创行 URL 与日期可填 `-`。

### 2.2 件② 引用来源登记表

许可分档按六档写（清册口径，与 `meta.sources` 的四档枚举不同，不要混写）：

| 分档 | 适用 | 是否需 URL + 日期 |
|---|---|---|
| `原创` | 自产几何、文案、配置 | 否 |
| `GPL` | 模拟器源码/驱动资料 | 是 |
| `CC` | Wikipedia 等 CC 授权页面 | 是 |
| `licensed` | 明确授权但非开源（含商用限制） | 是 |
| `visual_reference_only` | 仅看图/看手册，不入库不贴图 | 是 |
| `需核实` | 许可表述存疑（如 GPLv2 与 GPLv2+ 说法不一） | 是，并在说明列写清待核点 |

完整样例表（三列硬要求：分档、URL、`YYYY-MM-DD` 访问日期）：

```markdown
| 资产 | 类型 | 许可分档 | 来源 URL | 访问日期 | 说明 |
|---|---|---|---|---|---|
| 装配体占位盒 | 网格 | 原创 | - | - | 8 顶点 / 12 三角面占位 |
| Wikipedia — Commodore VIC-20 | 文档 | CC | https://en.wikipedia.org/wiki/Commodore_VIC-20 | 2026-11-05 | 综合参数，仅转述未复制 |
| VICE 模拟器（xvic 驱动） | 软件 | GPL | https://vice-emu.sourceforge.io/ | 2026-11-05 | 运行方案参考，二进制不入库 |
| <厂商手册扫描件> | 扫描件 | visual_reference_only | https://example.org/manual | 2026-11-05 | 仅参数参考，未下载未粘贴 |
| <明确授权素材> | 图片 | licensed | https://example.org/asset | 2026-11-05 | 授权范围限定为文档引用 |
| <候选模拟器> | 软件 | 需核实 | https://example.org/x | 2026-11-05 | 许可版本表述待核实 |
```

写法要点：
- 日期一律 `YYYY-MM-DD`，不写 `2026.11.05`、`2026/11/05` 或「昨天」。
- 分档枚举**统一小写**（`cc` / `licensed` / `visual_reference_only`），中文说明另列，避免 `CC` 与 `cc` 混用造成扫描口径分歧（343-M 整改建议）。
- 每条第三方资产独立一行，URL 与日期同列成对，便于机器扫描。
- 说明列把边界写死：「未下载 / 未入库 / 未再分发」。
- `GPL` / `需核实` 只出现在 THIRD_PARTY 表内；`meta.sources[].license` 必须落回四档枚举。

### 2.3 件③ 红线段（ROM / BIOS / 固件不下载）——必填

无论机型有没有 ROM 依赖，**THIRD_PARTY.md 都必须出现红线段**（343-M 中 edvac 即因缺此段被判不合格）。固定写法：

```markdown
## 声明
- 本包未包含任何无授权或版权不明的第三方资产；`assemblies/*.gltf` 均为原创占位盒（8 顶点 / 12 三角面）。
- 上表第三方条目仅作清单级引用（文字转述 + 出处），未下载、未再分发任何受版权保护的图片、文本全文或二进制。
- **ROM/系统红线**：<机型> 的 <Monitor ROM / BASIC ROM / BIOS> 属受版权保护固件，本包**未下载、未提供、未内嵌、未再分发**任何 ROM、BIOS、固件或磁盘/纸带镜像；真跑所需 ROM 由使用者自备并自行确认授权。
- **模拟器红线**：模拟器二进制不入库，仅登记许可与官网地址。
```

无 ROM 依赖的机型（如 `bios_required=false`）也必须显式声明，替换红线段首句为：

```markdown
- **ROM/系统红线**：本机无 ROM/BIOS/固件依赖；如有相关镜像，一律不下载、不随附，由使用者自备。
```

对应字段联动：`runtime.bios_required=true` 的包必须有红线段并填 `bios_guide_url`；`false` 的包保留「无依赖」声明，避免审核误判。

### 2.4 复核基线（343-M）

33 包实扫结果：许可分档 33/33、URL 33/33（每包 2–6 条）、`YYYY-MM-DD` 日期 33/33、红线段 32/33（唯 edvac 缺失）。标杆母本为 `content/vic20/THIRD_PARTY.md`。v3 起红线段由「建议」升为「必填」，交接自检时必须勾选。

---

## 三、annotations 无孤儿写法（定义→引用闭环）

### 3.1 两个方向

| 方向 | 含义 | 校验状态 |
|---|---|---|
| 引用 → 定义 | `meta.json` 里出现的每个 annotation id 都能在 `annotations.json` 找到定义 | R-018 硬校验，缺定义 FAIL |
| 定义 → 引用 | `annotations.json` 里定义的每个 id 都至少被一处 `meta.json` 的 `"annotations": [...]` 引用 | **无自动校验，靠人工/脚本自查（v3 新增要求）** |

定义存在但无人引用，即为**孤儿**。孤儿不影响 `validate.py` 通过（343-L 五包 validate 全 PASS 但仍有 38 条孤儿），属于内容质量治理项，v3 起要求清零。

### 3.2 两种修法（二选一，不得两可）

- **甲：补引用**——在合适的 `assemblies[].annotations` 或 `components[].annotations` 中加入该 id。叙事类 `flow` 一般挂整机（`whole`）或相关装配体/部件，如 `builtin_basic` 挂 `rom`、`c64_predecessor` 挂 `whole`。
- **乙：删定义**——内容确已过时或重复，从 `annotations.json` 删除该条定义。

二选一后必须重跑统计确认孤儿数为 0；**不要**为了消孤儿把 id 硬塞进无关装配体，也不要保留「引用了但定义不存在」的悬空引用。

### 3.3 样例

`annotations/annotations.json`（含一条孤儿）：

```json
{
  "annotations": [
    { "id": "whole_role", "type": "role", "target": "whole", "text": "整机角色说明……" },
    { "id": "million_seller", "type": "flow", "target": "whole", "text": "销量破百万讲解……" },
    { "id": "builtin_basic", "type": "flow", "target": "rom", "text": "内置 BASIC 讲解……" }
  ]
}
```

`meta.json` 修正前（`builtin_basic` 未被任何节点引用 → 孤儿）：

```json
"assemblies": [
  { "id": "whole", "annotations": ["whole_role", "million_seller"] }
],
"components": [
  { "id": "rom", "annotations": ["rom_role"] }
]
```

修法甲（补引用，推荐用于叙事 flow）：

```json
"components": [
  { "id": "rom", "annotations": ["rom_role", "builtin_basic"] }
]
```

修法乙（删定义）：从 `annotations.json` 移除 `builtin_basic` 整条对象。

### 3.4 自查命令（PowerShell，结构化解析，勿用跨行正则）

```powershell
$p = 'D:\work\03\repo\content\<device-id>'
$m = Get-Content -Raw (Join-Path $p 'meta.json') | ConvertFrom-Json
$a = Get-Content -Raw (Join-Path $p 'annotations\annotations.json') | ConvertFrom-Json
$refs = @($m.assemblies.annotations) + @($m.components.annotations)
$orphans = @($a.annotations.id | Where-Object { $refs -notcontains $_ })
"孤儿数=$($orphans.Count)"
$orphans
```

> 口径提醒：343-L 曾用 `"annotations":\s*\[(.*?)\]` 正则统计，在美化多行 JSON 上无法跨行匹配，得到 refs=0 的假阴性；必须用上面的 JSON 结构化解析。期望输出「孤儿数=0」。

### 3.5 本轮基线（343-L）

抽查 5 包合计 38 条孤儿，全部为 `type=flow` 的历史/概念叙事标注（role 与 anim 均已正确引用）：

| 包 | 定义数 | 被引用数 | 孤儿数 |
|---|---|---|---|
| eniac | 25 | 17 | 8 |
| ibm5150 | 40 | 32 | 8 |
| pdp8 | 53 | 44 | 9 |
| vic20 | 30 | 24 | 6 |
| nokia-3310 | 33 | 26 | 7 |

新产包不得再引入此类孤儿；存量包整改由包负责人按 3.2 二选一执行。

---

## 四、encyclopedia 汉字基准：≥2500

### 4.1 硬指标

- `encyclopedia.md` 正文**≥2500 汉字**，这是 C1 百科卡的准入线；不足即视为内容不达标，不允许交付。
- 统计口径：与 343-L 复跑所用统计脚本一致（同一脚本、同一参数），标点、拉丁字母、数字与代码块不计入汉字。补字前后必须用同一脚本复跑，避免口径漂移。

### 4.2 343-L 实测基线

| 包 | 汉字数 | 结论 |
|---|---|---|
| eniac | 2,289 | **不达标（差 211 字）** |
| ibm5150 | 2,529 | 达标 |
| pdp8 | 2,546 | 达标 |
| vic20 | 2,609 | 达标 |
| nokia-3310 | 2,548 | 达标 |

### 4.3 eniac 2,289 的整改结论

eniac 以 2,289 汉字低于 2,500 门槛 211 字，是本轮唯一不达标样本。整改方向不是堆砌套话，而是把已有研究卡中的实质素材写进正文：ENIAC 六位女程序员、插线板编程的具体流程、30 吨重量与 17,468 只真空管等可视化细节。补齐后必须复跑汉字统计，确认 ≥2500 再销项。

### 4.4 避免「踩线」的写法

- 目标写到 **2,600 汉字左右**再收笔，给统计口径差异留余量；2,529 这类「刚好过线」的包一旦删改一段就会掉线。
- 每个小节至少 200–300 字实质内容，禁止用重复句、口号式排比凑数。
- 参数与年代句必须有来源或标「需核实」，字数不能靠编造史实换来。

---

## 五、验收命令示例

```powershell
# 1) 单包结构与文案校验（读 meta / runtime / THIRD_PARTY / annotations）
python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>
# 期望：末行「总计 N 条：PASS N，FAIL 0」，退出码 0；FAIL 必须为 0

# 2) 01 线日检（全局一致性与缓存）
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
# 期望：全 PASS、rc=0；缓存命中的检查项标注 skip/cached

# 3) 01 线目录入库闸门（目录 jsonl ↔ 内容包对齐）
py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate
# 期望：闸门通过、rc=0；无文件时可能 SKIP(0)，有错则 FAIL(1)
```

口径提醒：
- 第 1 条是**唯一以 FAIL 计数的硬闸门**；PDP-8 实测基线为 `PASS 72 / FAIL 0`，VIC-20 为 `PASS 84 / FAIL 0`。
- 第 2、3 条属 01 线脚本，03 线只调用、不改脚本；失败先看退出码与末 20 行输出，不要反复重试。
- Windows PowerShell 用 `py -3.7`，不要写 `python3`；路径无空格时不必加引号。
- 纯文档任务（如本模板）无内容包，`validate.py` 不适用；上列命令供**产包任务**自查。

---

## 六、交接自检清单

- [ ] `meta.id` 与目录名一致，kebab-case
- [ ] `era` 为整数且 `verify` 标记正确，无 null / estimated
- [ ] `sources` 每条有 URL、四档 license、`YYYY-MM-DD`
- [ ] `runtime.emulator` 与 01 线网关登记一致（不一致标「需核实」）
- [ ] `input_map` 全部为 `{map, key}` 对象，键名合法
- [ ] 引用→定义全存在，`validate.py` FAIL 0
- [ ] **定义→引用无孤儿，自查命令输出「孤儿数=0」**
- [ ] **`encyclopedia.md` ≥2500 汉字（建议 ≥2600）**
- [ ] **`THIRD_PARTY.md` 三件套齐全，红线段必填，非原创行有 URL 与 `YYYY-MM-DD`**
- [ ] 三条验收命令全绿，退出码均为 0
- [ ] README 内无未替换的 `<device-id>` 占位
