# 任务348-N_目录planned回填卡v2（348-N · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 343-K（第五/六批 60 台均无内容包，实际回填 0 条），本轮对第五/六批中「已完成并过闸」的 planned 条目执行回填（status=planned→done + 补 device_id）；产出回填说明 v2。只回填已完成项，未完成项一律不动。

## 二、前置（先读，绝对路径）

1. `D:\work\03\repo\docs\343K_目录回填说明.md` —— 343-K 产物（0 回填结论与未回填原因母本）。
2. `D:\work\03\repo\docs\catalog\目录条目挂接覆盖盘点滚动_v5.md` —— 第五批 30 台 planned、第六批 30 台 0xx 占位母本。
3. `D:\work\03\repo\docs\catalog\30台全done收尾核销_v1.md` —— planned→done 回填动作先例。
4. `D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl`、`D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl` —— 回填对象（先备份行再改）。
5. `D:\work\03\repo\docs\catalog\目录版本治理条款_v1.md` —— 只改 status/device_id、不改版本号条款。
6. `D:\work\03\repo\docs\research\研究卡系列总索引_v8.md` —— 第五/六批台名与证据段核对。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] **jsonl 回填**（只允许改以下两个文件的相关行）：
  `D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl`、`D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl`。
  规则：仅对「对应内容包已存在于 `D:\work\03\repo\content\<device-id>\` 且 `validate.py` FAIL 0」的 planned 条目执行 status→done、device_id 补填；只改这两个字段，id/name/era 不动。以下一律不动：0xx 占位条目（第六批 30 台）、未完成/未过闸条目、第四批 9 台真号、M-MP-000172（850，由 348-E 单独处理）。
- [ ] `D:\work\03\repo\docs\348N_目录回填说明v2.md`（≥3000 字节）：
  ①**回填清单表**：条目 id/机名/包路径/validate 日志摘要/回填前后状态（planned→done + device_id）；
  ②**未回填清单及原因**：逐条列未回填 planned 条目与原因（未产包/未过闸/0xx 占位/第四批真号/850）；
  ③**逐条 validate 日志全文**。
- [ ] `D:\work\03\repo\docs\TASK-348-N_完成报告.md`。

> 边界：只回填已完成并过闸的包；不产包、不 allocate、不新建条目、不改版本号。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 每个回填包：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>` → 要求 FAIL 0，逐条贴日志。
2. 回填后：`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → 要求 REF 全 0、FAIL 0，贴输出 + `CATREF_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
4. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → 无文件 SKIP(0)/有错 FAIL(1)，贴输出 + `INGEST_RC=0`。
5. 自证：贴回填说明字节数（>3000）+ 回填清单表 + 未回填清单命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；jsonl 只允许改 status 与 device_id 两个字段、只改本卡判定的已完成并过闸条目，不新建条目、不改 id/name/era、不改版本号。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸（validate FAIL 0）的包；未完成、未过闸、0xx 占位、第四批 9 台真号、850 一律不动。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-348-N_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段（含未回填条目去向）。
