# 内容包 README 模板 v2

> 03 线 TASK-343-R 交付。用于替换 02 线 `scaffold_device.py` 生成的骨架版 README（v1 见 `D:\work\02\repo\content\manchester-baby\README.md`，仅列「待办」、无字段口径、无验收命令）。
> 本模板**只作文档，不产包**；复制到 `content/<device-id>/README.md` 时按实际设备改写尖括号占位。

## 〇、这份 README 的定位

- README 是**作者交接文档**，说明「这个包由哪些文件构成、每个字段该写什么、怎么验、哪些事不能做」。
- 校验器 `validate.py` 只读 `meta.json` / `runtime.json` / `THIRD_PARTY.md` / `annotations/annotations.json`（见脚本 docstring），**不校验 README**；因此 README 写错不会让 FAIL，但会误导下一位作者。
- 与 v1 的差异：补齐字段枚举与取值口径、THIRD_PARTY 三件套写法、三条验收命令、红线段。

---

## 一、模板骨架

```text
content/<device-id>/
├── README.md                  # 本文（交接说明，不参与校验）
├── meta.json                  # 设备身份与来源（spec_version / era / sources）
├── runtime.json               # 模拟器、输出通道、输入映射
├── annotations/
│   └── annotations.json       # role / flow / anim 标注
├── encyclopedia.md            # C1 百科卡（≥2500 汉字）
├── THIRD_PARTY.md             # 第三方清册（三件套）
└── assemblies/  或  meshes/   # glTF 资产
```

### 1.1 meta.json

| 字段 | 填写要点 | 常见坑 |
|---|---|---|
| `meta.id` | kebab-case，与目录名一致，如 `pdp8`、`apple-ii` | 大写或下划线直接 FAIL（R-020） |
| `meta.name.zh/en` | 中文名放 zh，英文原名放 en | 旧包若为纯字符串，走 localized 回退警告（R-087） |
| `meta.spec_version` | 固定 `"0.2"` | 写 0.1 或 0.2.1 都 FAIL（R-071） |
| `meta.version` | semver，如 `1.0.0` | `1.0` 或 `v1.0.0` 不合法 |
| `meta.engine_min_version` | 与目标引擎对齐，如 `0.1.0` | 缺字段直接 FAIL |
| `meta.precision_level` | `L1`–`L4`；静态模型一般 `L2` | 写数字或小写 FAIL |
| `meta.era` | 整数年份，`1880 ≤ era ≤ 当年+1` | **不得 null、不得 estimated**；拿不准填估计年份并 `verify: true`（见 `docs/catalog/年代字段回填规范_v1.md`） |
| `meta.manufacturer` | 官方厂商名，保留原文大小写 | 中文厂商名可放 description，不塞这里 |
| `meta.category` | 设备大类，如 `computer` / `personal-computer` | 与目录登记保持同一词表 |
| `meta.description` / `meta.intro` | description 一句话；intro 建议 zh/en 双语，80–200 字 | intro 只写 zh 会触发回退警告 |
| `meta.sources[]` | 每项必带 `type` / `title` / `url`（http/https）/ `license` / `accessed_at`（`YYYY-MM-DD`） | license 只认 `public_domain` / `cc` / `licensed` / `visual_reference_only` 四档（R-053） |

样例（sources 单条）：

```json
{
  "type": "documentation",
  "title": "Wikipedia — PDP-8",
  "url": "https://en.wikipedia.org/wiki/PDP-8",
  "license": "cc",
  "accessed_at": "2026-11-02"
}
```

### 1.2 runtime.json

| 字段 | 填写要点 |
|---|---|
| `emulator` | 已接线后端 id（如 `simh-pdp8` / `mame`）；尚未接线的包写 `"none"`（示例：`content/vic20/runtime.json`） |
| `version` | 模拟器版本或包版本，字符串 |
| `system` | 供后端识别的系统名，如 `apple2` |
| `media_hint` | 枚举：`none` / `cartridge` / `disk` / `firmware` / `tape` / `cd_rom` / `floppy` |
| `bios_required` | 布尔；需要 ROM/BIOS 的机型必须 `true`，并填 `bios_guide_url` |
| `bios_guide_url` | 合规引导页 URL；`bios_required=false` 时可为 `null` |
| `output_sinks[]` | `surface` 只能取 `internal_crt` / `external_crt` / `terminal` / `led` / `handheld_lcd` / `speaker` / `crt_display` / `indicator_lamps`（R-084） |
| `input_map` | **一律对象格式 `{ "map": ..., "key": ... }`**；map 取 `keyboard` / `mouse` / `joystick`；keyboard 键名 `KEY_[A-Z0-9_]+`，joystick 为 `axis_x`/`btn0` 等（R-086） |

要点：`input_map` 的动作名用设备逻辑令牌（如 `load_addr` / `exam` / `dep` / `start`），键位只是建议值，最终由 01 线 `input_profile.gd` 与 04 线绑定界面确认。

### 1.3 annotations/annotations.json

- 至少覆盖：每个装配体的 `*_role`、关键流程 `*_flow`、必要的 `*_anim`。
- `assemblies[].annotations` 与 `components[].annotations` 引用的 id 必须存在，否则 R-018 FAIL。
- `annotation.target` 必须指向真实 node/assembly/component（R-015）。
- anim 的 timeline：结构合法（R-080）、总时长不超预算（L2 为 180 秒，R-081）、C4 逐镜头 caption（R-082）、caption 内不得出现「需核实/待定/TBD」等未定标记（R-083）。
- sink 与 annotations 的 surface 必须闭环（R-085），即 runtime 声明的每个通道都能在标注里找到对应说明。

### 1.4 encyclopedia.md（C1 百科卡）

- 字数：**≥2500 汉字**（PDP-8 实测 2,546 汉字，见 `docs/TASK-23B_完成报告.md` §1）。
- 建议章节顺序：一句话总结 → 它是什么 → 技术档案 → 历史背景 → 为什么重要 → 深度解读一~N → 可以这样玩 → 在展厅里怎么看它 → 术语小词典 → 关键参数（面向玩家）→ 参考来源。
- 史实句必须能追到 `meta.sources` 或「需核实」；技术参数与实物尺寸同理。
- 结尾「参考来源」与 `THIRD_PARTY.md` 呼应，不另起一套来源编号。

### 1.5 assemblies/（或 meshes/）

| 线 | 目录约定 | 说明 |
|---|---|---|
| 02 线 | `assemblies/*.gltf` | 当前 schema 与 `mesh_ref` 写法主流 |
| 05 线 | `meshes/*.gltf` | 见 `apple-ii/meta.json` 的 `mesh_ref: "meshes/case.gltf"` |

- 两种目录都可被 `mesh_ref` 引用，**关键是路径存在**（R-016）。
- glTF 内节点名必须等于 `node_id`（小写蛇形，如 `core_memory_rack`），否则 R-090 FAIL。
- 占位阶段用原创单位盒（8 顶点 / 12 三角面），并在 `assemblies/MESHES.md` 或 README 记录真实尺寸依据与「需核实」项。

### 1.6 THIRD_PARTY.md

见第二节「三件套写法」，不再重复。

---

## 二、THIRD_PARTY 三件套写法

**三件套** = ①原创资产声明 ②引用来源登记表 ③红线声明。缺任何一件，语义不完整；缺文件本身直接 R-050 FAIL。

### 2.1 件① 原创资产声明

开头一段固定口径：

> 本包全部网格资产（`assemblies/*.gltf` 或 `meshes/*.gltf`）为**原创占位盒**，不包含任何第三方二进制资产。

表格里原创行可写 `原创`，来源 URL 与日期填 `-`；校验器对 `原创/自产/original` 行**豁免** URL 与日期检查（R-051 逻辑）。

### 2.2 件② 引用来源登记表

许可分档按下表六档写（与 `meta.sources` 的四档枚举不同，此处是清册口径）：

| 分档 | 适用 | 是否需 URL + 日期 |
|---|---|---|
| `原创` | 自产几何、文案、配置 | 否 |
| `GPL` | 模拟器源码/驱动资料 | 是 |
| `CC` | Wikipedia 等 CC 授权页面 | 是 |
| `licensed` | 明确授权但非开源（含商用限制） | 是 |
| `visual_reference_only` | 仅看图/看手册，不入库不贴图 | 是 |
| `需核实` | 许可表述存疑（如 GPLv2 与 GPLv2+ 说法不一） | 是，并在说明列写清待核点 |

样例表（可直接改写使用）：

```markdown
| 资产 | 类型 | 许可分档 | 来源 URL | 获取日期 | 说明 |
|---|---|---|---|---|---|
| 装配体占位盒 | 网格 | 原创 | - | - | 8 顶点 / 12 三角面占位 |
| Wikipedia — <机型> | 文档 | CC | https://example.org/wiki | 2026-11-02 | 综合参数，仅转述 |
| <模拟器> | 软件 | GPL | https://example.org/emu | 2026-11-02 | 运行方案参考，二进制不入库 |
| <厂商手册扫描件> | 扫描件 | visual_reference_only | https://example.org/manual | 2026-11-02 | 仅参数参考，未下载未粘贴 |
| <候选模拟器> | 软件 | 需核实 | https://example.org/x | 2026-11-02 | 许可版本表述待核实 |
```

注意：
- 日期一律 `YYYY-MM-DD`，不写「2026.11.02」或「昨天」。
- `GPL` / `需核实` 只出现在 THIRD_PARTY 表内；`meta.sources[].license` 必须落回四档枚举，两者不要混写。
- 说明列写「未下载 / 未入库 / 未再分发」，把边界写死在行内。

### 2.3 件③ 红线段（ROM / BIOS / 固件）

固定样例：

```markdown
- **ROM/系统红线**：<机型> 的 <Monitor ROM / BASIC ROM / BIOS> 属受版权保护固件，
  本包**未下载、未提供、未内嵌、未再分发**任何 ROM、BIOS、固件或磁盘/纸带镜像；
  真跑所需的 ROM 由使用者自备并自行确认授权。
- **模拟器红线**：模拟器二进制不入库，仅登记许可与官网地址。
```

对应字段：`runtime.bios_required=true` 的包必须有此段，并填 `bios_guide_url`；`false` 的包也建议保留一句「本机无 ROM 依赖」，避免审核误判。

---

## 三、验收命令示例

```powershell
# 1) 单包结构与文案校验（02 线校验器 v0.2，读 meta/runtime/THIRD_PARTY/annotations）
python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>
# 期望：末行「总计 N 条：PASS N，FAIL 0」，退出码 0

# 2) 01 线日检（全局一致性与缓存）
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
# 期望：无 FAIL，缓存命中的检查项标注 skip/cached

# 3) 01 线目录入库闸门（目录 jsonl ↔ 内容包对齐）
py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate
# 期望：gate 通过，退出码 0；新增设备需先 allocate 目录号
```

口径提醒：
- 第 1 条是**唯一以 FAIL 计数的硬闸门**；`PASS 72 / FAIL 0` 是 PDP-8 的实测基线（`docs/TASK-23B_完成报告.md` §1）。
- 第 2、3 条属 01 线脚本，03 线只调用不改脚本；命令失败先看退出码与末 20 行输出，不要反复重试。
- Windows PowerShell 下用 `py -3.7` 而非 `python3`；路径含反斜杠，不必加引号（无空格时）。

---

## 四、红线示例段（可直接贴进包 README）

```markdown
## 红线

1. **只改包内文件**：本任务只允许改 `content/<device-id>/` 下的文件；不改其他包、不改 `content/schema/`、不改任何 `jsonl`。
2. **不下载二进制**：不下载 ROM、BIOS、固件、模拟器可执行文件、系统镜像、贴图、扫描件或照片。
3. **不产包、不代点头**：新建包需先 allocate 目录号并获点头；本 README 不构成上线许可。
4. **史实可追溯**：所有年代、参数、尺寸、事件句必须标来源（`meta.sources` 编号或文件路径），无来源处标「需核实」。
5. **不臆造**：任务卡与正文口径冲突时，以正文为准并在文档顶部写明差异（参考 `docs/research/真跑联动文案_343P.md` §〇）。
```

---

## 五、交接检查清单（作者自检）

- [ ] `meta.id` 与目录名一致，kebab-case
- [ ] `era` 为整数且 `verify` 标记正确
- [ ] `sources` 每条有 URL、四档 license、`YYYY-MM-DD`
- [ ] `runtime.emulator` 与 01 线网关登记一致（不一致标「需核实」）
- [ ] `input_map` 全部为 `{map,key}` 对象，键名合法
- [ ] 所有 annotation 引用存在，timeline 不超预算
- [ ] `encyclopedia.md` ≥2500 汉字
- [ ] `THIRD_PARTY.md` 三件套齐全，非原创行有 URL 与日期
- [ ] 三条验收命令全绿
- [ ] README 内无未替换的 `<device-id>` 占位
