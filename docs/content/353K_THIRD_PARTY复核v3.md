# THIRD_PARTY 三件套复核 v3（353-K）

> 03 线 TASK-353-K 交付。承接 348-L《THIRD_PARTY 三件套复核 v2》，对全量 34 个内容包（含 353-C 新产 amstrad-cpc464）的 `THIRD_PARTY.md` 执行三件套复核与红线段核查。**本卡只出复核报告，不改 content 包、不改 jsonl、不下载任何资源。**

## 一、复核范围与方法

**范围**：`D:\work\03\repo\content\` 下全部 34 个内容包的 `THIRD_PARTY.md`。

**三件套定义**（每张第三方资产行必须同时含）：
1. **许可分档**：cc / visual_reference_only / licensed / pd / 原创（五档之一）；
2. **来源 URL**：http/https 链接；
3. **获取日期**：YYYY-MM-DD 格式。

**红线段核查口径**（双口径如实登记，不混判）：
- **口径 A（严格）**：含 `不下载` / `不随附` / `用户自备` 任一关键词；
- **口径 B（宽泛）**：口径 A 关键词 OR `未下载`。

## 二、复核结果

| 指标 | 数值 |
|---|---|
| 内容包总数 | 34 |
| THIRD_PARTY.md 存在 | 34（100%） |
| 三件套全过（许可+URL+日期） | 34（100%） |
| 红线段口径 B（宽泛，含未下载） | 34（100%） |
| 红线段口径 A（严格，不含未下载） | 9（26.5%） |

**口径 A 通过的 9 包**：amiga-1000、amstrad-cpc464、edvac、next、nokia-3310、nokia-8110、palm-pilot、pdp8、sparcstation-1。

**口径 A 未通过但口径 B 通过的 25 包**：altair-8800、amiga500、atari-st、bbcmicro、cdc-6600、commodore64、cray-1、data-general-nova、dynatac-8000x、edsac、eniac、hp-2100、ibm5150、iphone、macintosh128k、manchester-baby、pdp11、pet2001、system360、trs80-model1、univac-1、vax11、vic20、x68000、zx-spectrum。这些包使用「未下载」措辞，语义上已声明不下载资产，但未使用口径 A 的严格关键词。

## 三、与 348-L v2 的差异

| 项 | 348-L v2（33 包） | 353-K v3（34 包） |
|---|---|---|
| 包总数 | 33 | 34（+amstrad-cpc464） |
| 三件套全过 | 33 | 34 |
| 红线口径 A | 7 | 9（+amstrad-cpc464、pdp8 转产补红线） |
| 红线口径 B | 33 | 34 |

> 说明：353-F 转产 pdp8 时在 THIRD_PARTY.md 中补写了「不下载、不随附、不内置」严格红线段，使 pdp8 从口径 B 升至口径 A；353-C 新产 amstrad-cpc464 自带严格红线段。

## 四、结论与建议

1. **三件套**：34 包全部通过，无遗漏。
2. **红线段**：口径 B 全过（34/34），口径 A 部分通过（9/34）。句式差异如实记录，**不得把口径 B 的通过改判为口径 A**。
3. **建议**（不强制，不改包）：后续产包与转产时，红线段优先使用口径 A 关键词（不下载 / 不随附 / 用户自备），以保持表述一致性；已使用「未下载」的包不强制改写，语义已合规。
4. 本卡不改任何 content 包，所有结论为复核登记，不代表整改。

## 五、边界声明

- 本卡**未修改任何 content 包的 THIRD_PARTY.md**，仅做只读复核。
- 不下载 ROM/BIOS/固件/二进制/图片。
- 不 allocate、不改 jsonl、不产包。
- 正式收口由统筹负责，本卡不做任何 git 操作。
