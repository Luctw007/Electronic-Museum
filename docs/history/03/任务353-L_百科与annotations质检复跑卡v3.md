# 任务353-L_百科与annotations质检复跑卡v3（353-L · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 353-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 348-M 的百科与 annotations 质检复跑 v2 结论（5 包 encyclopedia 均 ≥2500 汉字、孤儿 38→0、validate FAIL 0），重做 v3 复跑：对同 5 包复验汉字数、annotations 孤儿与 validate；本轮若有 353-C 新产包、353-F 转产包，一并纳入质检。本卡只质检登记，不改包、不产包、不改 jsonl。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\348M_质检复跑v2.md` —— 上轮质检母本（5 包汉字数、孤儿检查命令、validate 复跑）。
2. `D:\work\03\repo\docs\343L_质检复跑.md` —— 343-L 母本（eniac 2,289、38 条 flow 孤儿）。
3. `D:\work\03\repo\docs\内容包README模板_v3.md` —— ≥2500 汉字基准与孤儿自查命令口径。
4. 若 353-C/F 已产/转产：`D:\work\03\repo\docs\TASK-353-C_完成报告.md`、`TASK-353-F_完成报告.md`。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\353L_质检复跑v3.md`（≥2500 字节）：
  ① 复跑范围（5 包 + 本轮新增产包/转产包）；
  ② encyclopedia.md 汉字数统计表（命令沿用 348-M 同款正则，≥2500 阈值逐包判定）；
  ③ annotations 孤儿检查表（定义数/被引用数/孤儿数，须用 JSON 结构化解析，勿用跨行正则）；
  ④ validate 复跑结果表（逐包 PASS/FAIL/退出码）；
  ⑤ 不合格项清单与整改建议（只登记，不改包）。

> 边界：只质检登记，不改包、不产包、不改 jsonl。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 逐包 `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<device-id>` → **要求 FAIL 0**，贴输出尾部 + 退出码。
2. 汉字数命令（348-M 同款正则）逐包输出贴出。
3. 孤儿检查（JSON 结构化解析）输出贴出，期望「孤儿数=0」。
4. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0。

## 五、积分上限

≤ 240 积分（质检登记卡，不改包）。

## 六、红线

- 只改 `D:\work\03\`；只质检登记，不改包、不产包、不改 jsonl。
- 统计口径与 348-M 保持一致（同脚本、同参数），禁止为达标换口径。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- git/代理/PAT/推送一律不做——收口由统筹负责。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-353-L_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、逐条命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段。
