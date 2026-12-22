# 任务348-C_flow孤儿清理整改卡（348-C · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

343-L 质检发现 5 包（eniac/ibm5150/pdp8/vic20/nokia-3310）共存在 38 条 flow 孤儿（annotations.json 中定义但 meta.json 未引用的 id）。本卡逐条清理这 38 条孤儿（「补引用」或「删定义」二选一），并逐包复跑 validate；产出清理记录。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\343L_质检复跑.md` —— 343-L 产物（5 包 38 条孤儿清单母本）。
2. `D:\work\03\repo\docs\343轮总览.md` 第「二、关键结论」第 7 条 —— 质检缺口登记母本。
3. 5 包整改对象（每包 annotations 与 meta.json）：`D:\work\03\repo\content\eniac\`、`D:\work\03\repo\content\ibm5150\`、`D:\work\03\repo\content\pdp8\`、`D:\work\03\repo\content\vic20\`、`D:\work\03\repo\content\nokia-3310\`。
4. `D:\work\02\repo\tools\validate\validate.py` —— 校验器（整改后复跑）。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] **5 包孤儿清理**：对 38 条孤儿逐条决策（「补引用」= 在 meta.json 的 `"annotations": [...]` 中补该 id；「删定义」= 在 annotations/annotations.json 中删该 id 定义），每包处理后孤儿=0。
- [ ] `D:\work\03\repo\docs\348C_flow孤儿清理.md`（≥2000 字节）：
  ①**38 条孤儿逐条决策表**（包/孤儿 id/决策「补引用」或「删定义」/理由）；
  ②**每包清理前后孤儿数对比**（38 → 0）；
  ③**逐包 validate 复跑日志**（FAIL 0）。
- [ ] `D:\work\03\repo\docs\TASK-348-C_完成报告.md`。

> 边界：只改上述 5 包的 annotations/annotations.json 与 meta.json 的 annotations 引用段；不改 encyclopedia、不改 THIRD_PARTY、不改 jsonl。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 孤儿检查命令（每包清理后各跑一次，期望孤儿为空）：
   `$m = Get-Content -Raw 'D:\work\03\repo\content\<id>\meta.json'; $refs = ([regex]::Matches($m, '"annotations":\s*\[(.*?)\]') | ForEach-Object { [regex]::Matches($_.Groups[1].Value, '"([^"]+)"') | ForEach-Object { $_.Groups[1].Value } }) | Sort-Object -Unique; $a = Get-Content -Raw 'D:\work\03\repo\content\<id>\annotations\annotations.json'; $def = [regex]::Matches($a, '"id":\s*"([^"]+)"') | ForEach-Object { $_.Groups[1].Value }; "孤儿: " + (($def | Where-Object { $refs -notcontains $_ }) -join ', ')`
   （5 包逐一跑，贴输出，均为空。）
2. 每包：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<id>` → FAIL 0，贴日志。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`；`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → SKIP(0)/FAIL(1)，贴输出 + `INGEST_RC=0`。
4. 自证：贴清理记录字节数（>2000）+ 38 条逐条决策表 + 每包孤儿 0 结论行命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；本卡只改上述 5 包的 annotations 与 meta.json 引用段，不改 encyclopedia/THIRD_PARTY、不动 jsonl、不动其他包。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸的包；本卡无回填。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-348-C_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段。
