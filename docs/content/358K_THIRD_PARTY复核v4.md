# THIRD_PARTY 三件套复核 v4（358-K）

> 03 线 TASK-358-K 交付。承接 353-K《THIRD_PARTY 三件套复核 v3》，对全量 35 个内容包（含 358-B 新产 atari-800、358-F 转产 pdp11 增 5 行原创）的 `THIRD_PARTY.md` 执行三件套复核与红线段核查。**本卡只出复核报告，不改 content 包、不改 jsonl、不下载任何资源。**

## 一、复核范围与方法

**范围**：`\\LUCTW\work\03\repo\content\` 下全部 35 个内容包的 `THIRD_PARTY.md`。本机无 D: 盘，实扫走 UNC 路径，Python 逐包解析表格行（`C:\Users\L\.trae-cn\tools\py312\python.exe`）。

**三件套定义**（每张第三方资产行必须同时含）：
1. **许可分档**：cc / visual_reference_only / licensed / pd（公共领域）/ 原创（五档之一；黎明厅旧模板沿用中文别名「公共领域 / 授权许可 / 仅视觉参考 / CC」）；
2. **来源 URL**：http/https 链接（原创行以「（03 线自制）」登记，属豁免）；
3. **获取日期**：YYYY-MM-DD 格式。

**红线段核查口径**（双口径如实登记，不混判）：
- **口径 A（严格）**：含 `不下载` / `不随附` / `用户自备` 任一关键词；
- **口径 B（宽泛）**：口径 A 关键词 OR `未下载`。

## 二、复核结果

| 指标 | 数值 |
|---|---|
| 内容包总数 | 35 |
| THIRD_PARTY.md 存在 | 35（100%） |
| 资产行合计（第三方 / 原创） | 142（125 / 17） |
| 三件套全过（许可+URL+日期） | 35（100%），125 行第三方行空 0 行 |
| 红线段口径 B（宽泛，含未下载） | 35（100%） |
| 红线段口径 A（严格，不含未下载） | 10（28.6%） |

**口径 A 通过的 10 包**：amiga-1000、amstrad-cpc464、atari-800、edvac、next、nokia-3310、nokia-8110、palm-pilot、pdp8、sparcstation-1。

**口径 A 未通过但口径 B 通过的 25 包**：altair-8800、amiga500、atari-st、bbcmicro、cdc-6600、commodore64、cray-1、data-general-nova、dynatac-8000x、edsac、eniac、hp-2100、ibm5150、iphone、macintosh128k、manchester-baby、pdp11、pet2001、system360、trs80-model1、univac-1、vax11、vic20、x68000、zx-spectrum。这些包使用「未下载」措辞，语义上已声明不下载资产，但未使用口径 A 的严格关键词。

## 三、本轮新增/变更覆盖

### 3.1 atari-800（358-B 新产，4 行第三方）

- 三件套 4/4 齐备（Wikipedia、Computer History Museum、Atari800 候选、Altirra 候选，分档 cc / visual_reference_only / licensed）。
- 红线段口径 A：自带标准严格句「本包**不下载、不随附、不内置**任何 Atari OS ROM、BASIC ROM、卡带镜像或模拟器二进制」，另注明候选模拟器许可与成熟度均「需核实」、须由使用者自备合法 ROM → 直接计入口径 A。

### 3.2 pdp11（358-F 网格转产，增 5 行原创）

- THIRD_PARTY.md 由 4 行第三方扩展为 9 行（4 第三方 + 5 原创网格：console.gltf / cpu_cabinet.gltf / disk_rk05.gltf / tape_tu10.gltf / unibus_rack.gltf，均为「16 顶点 / 24 三角面，无第三方资产」）。
- **红线段口径仍为 B（未升级）**：声明仍为通用句「未下载、未再分发任何受版权保护的图片、文本全文或二进制」，无专属「不下载、不随附、不内置」句。故 pdp11 仍列口径 B，本轮转产只增原创行、未补红线措辞。

## 四、26 包红线措辞统一遗留登记（只登记句式差异，不改包）

> 348-L 登记的「26 包红线措辞统一」遗留，经 353-F（pdp8 转产补标准严格句）后降为 25 包；本轮 358 未再减少（pdp11 转产未补红线句、atari-800 为新产自带严格句）。25 包句式差异如下，均只登记不改包：

| 句式族 | 包数 | 代表措辞 | 包 |
|---|---|---|---|
| ①「未下载、未提供任何…」 | 14 | 「本包未下载、未提供任何 ROM / BIOS / 固件 / 系统镜像」 | altair-8800、amiga500、atari-st、bbcmicro、commodore64、dynatac-8000x、ibm5150、iphone、macintosh128k、pet2001、trs80-model1、vic20、x68000、zx-spectrum |
| ②「未下载任何 ROM / 纸带 / 磁带镜像 / 固件」 | 5 | 「本包未下载、未再分发任何磁带镜像或固件」 | cdc-6600、cray-1、data-general-nova、hp-2100、univac-1 |
| ③「未下载、未内嵌」模拟器 / 系统镜像句 | 2 | 「本包未下载、未内嵌任何 Hercules / VMS 二进制」 | system360、vax11 |
| ④ 仅通用声明句 / 黎明厅旧模板 | 4 | 「未下载、未再分发…」（pdp11）；「未下载、未嵌入」（edsac、manchester-baby）；表内「未下载粘贴」（eniac） | edsac、eniac、manchester-baby、pdp11 |

口径 A 通过的 10 包中，仅 4 包使用「不下载、不随附、不内置 + 用户自备」标准严格句（amstrad-cpc464、atari-800、edvac、pdp8）；其余 6 包为「不入库、不下载、不提供、不再分发 + 用户自备」（amiga-1000、sparcstation-1；其中 amiga-1000 另有「不随附」）或「不下载二进制」预留槽位句（next、nokia-3310、nokia-8110、palm-pilot）——均命中口径 A 关键词，故判通过，句式亦如实登记。

## 五、与 353-K v3 的差异

| 项 | 353-K v3（34 包） | 358-K v4（35 包） |
|---|---|---|
| 包总数 | 34 | 35（+atari-800） |
| 三件套全过 | 34 | 35 |
| 红线口径 A | 9 | 10（+atari-800） |
| 红线口径 B | 34 | 35 |
| 口径 A 未过（口径 B 过） | 25 | 25（pdp11 转产增 5 原创行，但红线句未升级，仍在口径 B） |

## 六、结论与建议

1. **三件套**：35 包全部通过，125 行第三方资产行无一缺分档、缺 URL、缺日期。
2. **红线段**：口径 B 全过（35/35），口径 A 部分通过（10/35）。句式差异如实记录，**不得把口径 B 的通过改判为口径 A**。
3. **26 包（现 25 包）红线措辞统一遗留**：继续只登记、不改包。
4. **建议**（不强制，不改包）：后续产包与转产，红线段优先使用标准严格句「不下载、不随附、不内置……用户自备」；pdp11 转产时仅补原创行、未补红线句，建议下一轮转产（若有）时一并补标准句。
5. 本卡不改任何 content 包，所有结论为复核登记，不代表整改。

## 七、边界声明

- 本卡**未修改任何 content 包的 THIRD_PARTY.md**，仅做只读复核。
- 不下载 ROM/BIOS/固件/二进制/图片。
- 不 allocate、不改 jsonl、不产包。
- 正式收口由统筹负责，本卡不做任何 git 操作。
- 本卡唯一新增文件即本文档与完成报告。
