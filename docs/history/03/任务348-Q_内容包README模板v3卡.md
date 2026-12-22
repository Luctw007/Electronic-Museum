# 任务348-Q_内容包README模板v3卡（348-Q · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 343-R（README 模板 v2），滚动更新为 v3，纳入本轮新增口径（flow 孤儿规避写法、THIRD_PARTY 红线段必填、encyclopedia ≥2500 汉字基准）；产出模板 v3，供后续产包任务直接取用。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\内容包README模板_v2.md` —— 343-R 产物（v2 母本）。
2. `D:\work\03\repo\docs\343L_质检复跑.md`、`D:\work\03\repo\docs\343M_THIRD_PARTY复核.md` —— 本轮新增口径来源（eniac 汉字不达标、flow 孤儿、edvac 缺红线段）。
3. `D:\work\03\repo\content\vic20\THIRD_PARTY.md`、`D:\work\03\repo\content\vic20\encyclopedia.md`、`D:\work\03\repo\content\vic20\meta.json` —— 取例标杆母本（分档+URL+日期+红线段齐备）。
4. `D:\work\02\repo\tools\validate\validate.py` —— 验收命令来源。
5. `D:\work\03\repo\docs\catalog\年代字段回填规范_v1.md` —— 字段口径参照。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\内容包README模板_v3.md`（≥2500 字节）：
  ①**模板骨架**：meta.json / runtime.json / annotations / encyclopedia.md / THIRD_PARTY.md / assemblies（或 meshes）各段填写说明与要点；
  ②**THIRD_PARTY 三件套 + 红线段写法**：许可分档列（原创/GPL/CC/licensed/visual_reference_only/需核实）、URL 列、访问日期列（YYYY-MM-DD）样例 + 红线段（ROM/BIOS/固件不下载）**必填**样例；
  ③**annotations 无孤儿写法**：定义 id 必须全部被 meta.json `"annotations": [...]` 引用（补引用或删定义二选一），附样例；
  ④**encyclopedia 汉字基准**：≥2500 汉字（对照 343-L eniac 2,289 不达标整改结论）；
  ⑤**验收命令示例**：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>`（FAIL 0）、`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache`、`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate`。
- [ ] `D:\work\03\repo\docs\TASK-348-Q_完成报告.md`。

> 边界：只出模板文档，不新建包、不修改任何现有包。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → 无文件 SKIP(0)/有错 FAIL(1)，贴输出 + `INGEST_RC=0`。
3. 本任务纯文档无产包，`D:\work\02\repo\tools\validate\validate.py` 不适用（模板内仅作示例引用）。
4. 自证：贴交付物字节数（>2500）+ 三件套+红线段样例 + 无孤儿写法 + 汉字基准 + 验收命令示例行命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；本任务只写模板，不新建包、不修改任何现有包、不动 jsonl。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸的包；本卡无回填。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-348-Q_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段。
