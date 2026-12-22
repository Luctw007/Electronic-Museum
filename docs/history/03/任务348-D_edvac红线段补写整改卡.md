# 任务348-D_edvac红线段补写整改卡（348-D · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

343-M 复核发现 edvac 包 THIRD_PARTY.md 缺显式红线段（ROM/BIOS/固件不下载声明，33 包中唯一不合规）。本卡为 edvac 补写红线段并复跑 validate；产出整改记录，本卡是唯一允许改写该包文件的卡。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\343M_THIRD_PARTY复核.md` —— 343-M 产物（edvac 缺红线段结论母本）。
2. `D:\work\03\repo\docs\343轮总览.md` 第「二、关键结论」第 8 条 —— THIRD_PARTY 整改登记母本。
3. `D:\work\03\repo\content\edvac\THIRD_PARTY.md` —— 整改对象（唯一允许改写的包文件）。
4. `D:\work\03\repo\content\vic20\THIRD_PARTY.md` —— 红线段写法标杆（分档+URL+日期+红线段齐备）。
5. `D:\work\03\repo\docs\research\第三批THIRD_PARTY三件套备底_v1.md` —— 三件套口径母本（红线段写法）。
6. `D:\work\02\repo\tools\validate\validate.py` —— 校验器（整改后复跑）。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] **包文件整改**：`D:\work\03\repo\content\edvac\THIRD_PARTY.md` —— 补写显式红线段（明确「ROM/BIOS/固件/二进制/贴图一律不下载、不随附、用户自备」），保持分档/URL/访问日期三件套齐备；不改 meta.json、不改 encyclopedia。
- [ ] `D:\work\03\repo\docs\348D_edvac红线段整改.md`（≥1200 字节）：
  ①**整改前后对比**（缺红线段 → 已补红线段原文）；
  ②**validate 复跑日志**（FAIL 0）。
- [ ] `D:\work\03\repo\docs\TASK-348-D_完成报告.md`。

> 边界：只改 edvac 包 THIRD_PARTY.md 一个文件；不改其他包、不改 jsonl、不产包。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 红线段检查命令（整改前后各跑一次，贴输出）：
   `$t = Get-Content -Raw 'D:\work\03\repo\content\edvac\THIRD_PARTY.md'; if ($t -match '不下载|不随附|用户自备') { '红线段: 存在' } else { '红线段: 缺失' }` → 整改后「存在」。
2. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\edvac` → FAIL 0，贴日志。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`；`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → SKIP(0)/FAIL(1)，贴输出 + `INGEST_RC=0`。
4. 自证：贴整改记录字节数（>1200）+ 红线段前后对比 + validate FAIL 0 日志命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；本卡只改 edvac 包 THIRD_PARTY.md 一个文件，不动 meta.json/encyclopedia、不动其他包、不动 jsonl。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸的包；本卡无回填。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-348-D_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段。
