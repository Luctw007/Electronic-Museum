# 任务348-E_BlackBerry850目录登记卡（348-E · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 348-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

按 343-B 裁决案 A（定案入册 M-MP-000172，device_id=blackberry-850），在 850 包产包过闸后把 M-MP-000172 回填为 done 并补 device_id；产出登记说明。若 850 包尚未过闸，本卡只登记待回填状态、不落盘。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\research\BlackBerry850补录裁决_343B.md` —— 343-B 裁决书（案 A 结论母本）。
2. `D:\work\03\repo\docs\343轮总览.md` 第「二、关键结论」第 1 条 —— 850 裁决登记母本（目录缺失待补录）。
3. `D:\work\03\repo\docs\research\研究卡系列总索引_v8.md` 第「二、新增登记段一」 —— 850 登记母本。
4. `D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl` —— 回填对象（先备份行再改，只改 status/device_id 两字段）。
5. `D:\work\03\repo\docs\catalog\目录版本治理条款_v1.md` —— 只改 status/device_id、不改版本号条款。
6. `D:\work\02\repo\tools\validate\validate.py` —— 过闸依据（850 包须 FAIL 0）。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] **jsonl 回填**（仅当 850 包已过闸时执行）：`D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl` 中 M-MP-000172 行 status→done、device_id 补 `blackberry-850`；只改这两字段，id/name/era 不动。若 850 包未产或 validate 未 FAIL 0，本卡不落盘、只登记待回填。
- [ ] `D:\work\03\repo\docs\research\BlackBerry850目录登记_348E.md`（≥1800 字节）：
  ①**回填前后状态对比**（M-MP-000172：缺失/planned → done + device_id=blackberry-850，或「待过闸未回填」）；
  ②**过闸依据日志**（850 包 validate FAIL 0 摘要，若未过闸则登记阻塞原因）；
  ③**边界声明**（须先「01 线登记 172 + 用户/统筹点头 + 产包过闸」三步，缺一不落盘）。
- [ ] `D:\work\03\repo\docs\TASK-348-E_完成报告.md`。

> 边界：只回填 M-MP-000172 一行；不新建条目、不改版本号、不产包、不代点头。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 过闸依据（若已回填）：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\blackberry-850` → FAIL 0，贴日志。
2. 回填后：`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF 全 0、FAIL 0，贴输出 + `CATREF_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`；`py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → SKIP(0)/FAIL(1)，贴输出 + `INGEST_RC=0`。
4. 自证：贴登记说明字节数（>1800）+ M-MP-000172 状态对比行 + 过闸/待回填声明命中。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

- 只改 `D:\work\03\`；jsonl 只允许改 M-MP-000172 一行的 status 与 device_id 两字段，不新建条目、不改 id/name/era、不改版本号。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- 目录回填只回填已完成并过闸（validate FAIL 0）的包；850 包未过闸一律不落盘。
- git 收口由统筹负责，本线不做任何 git 操作。
- 禁止低质产出；完成报告 500–600 字（不含日志块）。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-348-E_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、每条验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段（含 850 过闸状态去向）。
