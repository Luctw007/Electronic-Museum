# 任务348-M_百科与annotations质检复跑卡v2（348-M · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 343-L（5 包质检：eniac 2,289 汉字不达标、5 包 38 条 flow 孤儿），在 348-B（eniac 补汉字）与 348-C（孤儿清理）完成后复跑 5 包 encyclopedia 汉字数与 annotations 孤儿检查 + validate；产出质检复跑 v2，只质检登记不改包。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\343L_质检复跑.md` —— 343-L 产物（5 包质检母本）。
2. `D:\work\03\repo\docs\348B_eniac百科整改.md`、`D:\work\03\repo\docs\348C_flow孤儿清理.md`（如已产）—— 348-B/C 整改记录母本。
3. `D:\work\03\repo\docs\TASK-93A_完成报告.md`、`D:\work\03\repo\docs\TASK-83A_完成报告.md`、`D:\work\03\repo\docs\TASK-78A_完成报告.md` —— 百科汉字数标杆先例（2,609 / 2,542 / 2,557 汉字）。
4. `D:\work\02\repo\tools\validate\validate.py` —— 校验器（复跑用）。
5. 复跑 5 包（须与 343-L 一致）：`D:\work\03\repo\content\eniac\`、`D:\work\03\repo\content\ibm5150\`、`D:\work\03\repo\content\pdp8\`、`D:\work\03\repo\content\vic20\`、`D:\work\03\repo\content\nokia-3310\`。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\348M_质检复跑v2.md`（≥2500 字节）：
  ①**5 包 encyclopedia.md 汉字数统计表**（命令输出逐包贴出，重点复验 eniac 已 ≥2500）；
  ②**annotations 孤儿检查表**：逐包核对 annotations 定义 id 是否全被 meta.json 引用，重点复验 38 条孤儿已清（孤儿=0）；
  ③**validate 复跑结果表**：每包 FAIL 0 日志摘要；
  ④**不合格项清单与整改建议**：如有 <2500 或孤儿>0 的包，登记整改建议（本卡只登记，不改包）。
- [ ] `D:\work\03\repo\docs\TASK-348-M_完成报告.md`。

> 边界：只质检登记，不改包、不产包、不改 jsonl。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 汉字数命令（贴输出）：
   `foreach ($id in @('eniac','ibm5150','pdp8','vic20','nokia-3310')) { $t = Get-Content -Raw ("D:\work\03\repo\content\{0}\encyclopedia.md" -f $id); "{0}: {1}" -f $id, ([regex]::Matches($t, '[\u4e00-\u9fff]')).Count }` → 每包 ≥2500。
2. 孤儿检查命令（贴输出，期望孤儿为空）：
   `$m = Get-Content -Raw 'D:\work\03\repo\content\ibm5150\meta.json'; $refs = ([regex]::Matches($m, '"annotations":\s*\[(.*?)\]') | ForEach-Object { [regex]::Matches($_.Groups[1].Value, '"([^"]+)"') | ForEach-Object { $_.Groups[1].Value } }) | Sort-Object -Unique; $a = Get-Content -Raw 'D:\work\03\repo\content\ibm5150\annotations\annotations.json'; $def = [regex]::Matches($a, '"id":\s*"([^"]+)"') | ForEach-Object { $_.Groups[1].Value }; "孤儿: " + (($def | Where-Object { $refs -notcontains $_ }) -join ', ')`
   （其余 4 包同法逐包跑，贴输出。）
3. 每包：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>` → FAIL 0，贴日志。
4. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`；`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → SKIP(0)/FAIL(1)，贴输出 + `INGEST_RC=0`。
5. 自证：贴交付物字节数（>2500）+ 5 包统计表 + 孤儿 0 结论行命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；本任务只写质检报告，不动任何包文件、不动 jsonl。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸的包；本卡无回填。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-348-M_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段（含不合格项去向）。
