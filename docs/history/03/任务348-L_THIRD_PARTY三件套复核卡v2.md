# 任务348-L_THIRD_PARTY三件套复核卡v2（348-L · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 343-M（33 包三件套复核，结论 33/33 齐备、edvac 缺红线段），在 348-D 完成 edvac 红线段整改后复验 33 包 THIRD_PARTY 三件套（分档 + URL + 日期 + 红线段）；产出复核 v2，只复核登记不改包。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\343M_THIRD_PARTY复核.md` —— 343-M 产物（33 包复核母本）。
2. `D:\work\03\repo\docs\348D_edvac红线段整改.md`（如已产）—— edvac 红线段整改记录母本。
3. `D:\work\03\repo\docs\research\第三批THIRD_PARTY三件套备底_v1.md`、`D:\work\03\repo\docs\research\第四批THIRD_PARTY三件套备底_v1.md` —— 三件套口径母本。
4. 逐包文件：`D:\work\03\repo\content\<device-id>\THIRD_PARTY.md` —— 33 包全量复核对象（包清单以 `D:\work\03\repo\content\` 实扫为准，同 343-M 前置第 3 条 33 包清单）。
5. `D:\work\03\repo\content\vic20\THIRD_PARTY.md` —— 分档+URL+日期+红线段齐备标杆。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\348L_THIRD_PARTY复核v2.md`（≥3000 字节）：
  ①**33 包逐包复核表**：包名/分档列（原创、GPL、CC、licensed、visual_reference_only、需核实等逐行是否齐备）/URL 数/日期格式/红线段（重点复验 edvac 已补）/结论（合格/不合格）；
  ②**edvac 复验行**：明写 edvac 红线段整改前后状态（缺 → 已补）；
  ③**不合规项清单与整改建议**：如有缺分档/缺 URL/缺日期/缺红线段逐条登记（本卡只登记，不改包）。
- [ ] `D:\work\03\repo\docs\TASK-348-L_完成报告.md`。

> 边界：只复核登记，不改包、不产包、不改 jsonl。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 逐包扫描命令（贴输出）：
   `foreach ($d in (Get-ChildItem 'D:\work\03\repo\content' -Directory)) { $tp = Join-Path $d.FullName 'THIRD_PARTY.md'; if (Test-Path $tp) { $t = Get-Content -Raw $tp; $u = ([regex]::Matches($t, 'https?://')).Count; $dt = ([regex]::Matches($t, '20\d{2}-\d{2}-\d{2}')).Count; $tier = ([regex]::Matches($t, '原创|GPL|CC|licensed|visual_reference_only|需核实')).Count; $red = if ($t -match '不下载|不随附|用户自备') { '有' } else { '缺' }; "{0}|url={1}|date={2}|tier行={3}|红线={4}" -f $d.Name, $u, $dt, $tier, $red } }` → 33 包全覆盖，每包 url≥1、date≥1、红线=有。
2. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → 无文件 SKIP(0)/有错 FAIL(1)，贴输出 + `INGEST_RC=0`。
4. 本任务纯文档无产包，`D:\work\02\repo\tools\validate\validate.py` 不适用。
5. 自证：贴交付物字节数（>3000）+ 33 行复核表 + edvac 复验行 + 红线全「有」结论命中。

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

- 路径：`D:\work\03\repo\docs\TASK-348-L_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段（含不合规项去向）。
