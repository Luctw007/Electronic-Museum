# 任务343-M_THIRD_PARTY三件套复核卡（343-M · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 343-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

逐包复核 03 侧全部内容包的 THIRD_PARTY.md 三件套（许可分档 + URL + 访问日期），输出逐包复核表；只复核登记，不改包。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\research\第三批THIRD_PARTY三件套备底_v1.md`、`D:\work\03\repo\docs\research\第四批THIRD_PARTY三件套备底_v1.md` —— 三件套口径母本（分档/URL/日期写法）。
2. `D:\work\03\repo\docs\research\第三批有模拟器4台许可红线复核_v1.md` —— 许可分档与红线复核先例。
3. 逐包文件：`D:\work\03\repo\content\<device-id>\THIRD_PARTY.md` —— 33 包全量复核对象（包清单以 `D:\work\03\repo\content\` 实扫为准：eniac/edsac/edvac/manchester-baby/system360/cdc-6600/cray-1/univac-1/pdp8/pdp11/vax11/data-general-nova/hp-2100/altair-8800/amiga-1000/amiga500/atari-st/bbcmicro/commodore64/ibm5150/macintosh128k/next/pet2001/sparcstation-1/trs80-model1/vic20/x68000/zx-spectrum/dynatac-8000x/iphone/nokia-3310/nokia-8110/palm-pilot）。
4. 抽查参照：`D:\work\03\repo\content\vic20\THIRD_PARTY.md`（分档+URL+日期齐备标杆）。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\343M_THIRD_PARTY复核.md`（≥3000 字节）：
  ①**33 包逐包复核表**：包名/分档列（原创、GPL、CC、licensed、visual_reference_only、需核实等逐行是否齐备）/URL 数/日期格式（YYYY-MM-DD 且与 meta.sources 一致）/红线段（ROM/BIOS 不下载）/结论（合格/不合格）；
  ②**不合规项清单**：缺分档、缺 URL、缺日期、格式异常逐条登记；
  ③**整改建议**：逐条给出补法（本卡只登记，不改包）。
- [ ] `D:\work\03\repo\docs\TASK-343-M_完成报告.md`。

> 边界：只复核登记，不改包、不产包、不改 jsonl。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 逐包扫描命令（贴输出）：
   `foreach ($d in (Get-ChildItem 'D:\work\03\repo\content' -Directory)) { $tp = Join-Path $d.FullName 'THIRD_PARTY.md'; if (Test-Path $tp) { $t = Get-Content -Raw $tp; $u = ([regex]::Matches($t, 'https?://')).Count; $dt = ([regex]::Matches($t, '20\d{2}-\d{2}-\d{2}')).Count; $tier = ([regex]::Matches($t, '原创|GPL|CC|licensed|visual_reference_only|需核实')).Count; "{0}|url={1}|date={2}|tier行={3}" -f $d.Name, $u, $dt, $tier } }` → 33 包全覆盖，每包 url≥1 且 date≥1。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → 无文件 SKIP(0)/有错 FAIL(1)，贴输出 + `INGEST_RC=0`。
4. 本任务纯文档无产包，`validate.py` 不适用。
5. 自证：贴交付物字节数（>3000）+ 33 行复核表 + 不合规项清单命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；本任务只写复核报告，不动任何包文件、不动 jsonl。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸的包；本卡无回填。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-343-M_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段（含不合规项去向）。
