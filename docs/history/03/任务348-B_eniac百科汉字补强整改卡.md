# 任务348-B_eniac百科汉字补强整改卡（348-B · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

343-L 质检发现 eniac 包 encyclopedia.md 汉字数为 2,289，未达 ≥2500 基准（其余 4 包达标）。本卡把 eniac 百科补至 ≥2500 汉字并复跑 validate；产出整改记录，本卡是唯一允许改写该包文件的卡。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\343L_质检复跑.md` —— 343-L 产物（eniac 2,289 汉字不达标结论母本）。
2. `D:\work\03\repo\docs\343轮总览.md` 第「二、关键结论」第 7 条 —— 质检缺口登记母本（eniac 需补 211+ 汉字）。
3. `D:\work\03\repo\content\eniac\encyclopedia.md` —— 整改对象（唯一允许改写的包文件）。
4. `D:\work\03\repo\docs\research\hall-dawn\01_ENIAC.md` 与 `D:\work\03\repo\docs\research\黎明厅图鉴补强_343G.md` —— 可用素材母本（eniac 一节 ≥600 字，逐段标来源）。
5. `D:\work\02\repo\tools\validate\validate.py` —— 校验器（整改后复跑）。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] **包文件整改**：`D:\work\03\repo\content\eniac\encyclopedia.md` —— 补写至汉字数 ≥2500（相对 2,289 至少 +211 汉字），新增内容须有来源，无来源标「需核实」；不改 meta.json、不改 annotations、不改 THIRD_PARTY.md。
- [ ] `D:\work\03\repo\docs\348B_eniac百科整改.md`（≥1500 字节）：
  ①**整改前后汉字数对比表**（整改前 2,289 → 整改后 ≥2500）；
  ②**新增段落清单**（逐段列出增补点与来源/「需核实」标注）；
  ③**validate 复跑日志**（FAIL 0）。
- [ ] `D:\work\03\repo\docs\TASK-348-B_完成报告.md`。

> 边界：只改 eniac 包 encyclopedia.md 一个文件；不改其他包、不改 jsonl、不产包。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 汉字数命令（整改前后各跑一次，贴输出）：
   `$t = Get-Content -Raw 'D:\work\03\repo\content\eniac\encyclopedia.md'; ([regex]::Matches($t, '[\u4e00-\u9fff]')).Count` → 整改后 ≥2500。
2. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\eniac` → FAIL 0，贴日志。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`；`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → SKIP(0)/FAIL(1)，贴输出 + `INGEST_RC=0`。
4. 自证：贴整改记录字节数（>1500）+ 汉字数前后对比 + validate FAIL 0 日志命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；本卡只改 eniac 包 encyclopedia.md 一个文件，不动 meta.json/annotations/THIRD_PARTY.md，不动其他包、不动 jsonl。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸的包；本卡无回填。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-348-B_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段。
