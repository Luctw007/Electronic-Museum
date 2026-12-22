# 任务353-G_第五六批planned回填续卡（353-G · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 353-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 348-N（回填 0 条、776 条 planned 全 null）的结论，复核第五/六批与其余 planned 条目中「包存在且 validate FAIL 0」的候选，把 348-N 之后剩余可回填项逐个落地；本轮若有 353-C 产包过闸的新包，一并纳入回填。无满足条件者则如实登记 0 回填，不伪造。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\348N_目录回填说明v2.md` —— 上轮回填母本（776 planned 全 null、回填 0 条）。
2. `D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl`、`D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl`（只读实扫）。
3. `D:\work\03\repo\docs\catalog\目录版本治理条款_v1.md` —— 回填只改 status/device_id 的治理条款。
4. 若 353-C 已产包：`D:\work\03\repo\docs\TASK-353-C_完成报告.md`（产包过闸结果）。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\353G_目录回填说明v3.md`（≥2000 字节）：
  ① 本轮回填清单表（条目 id / 机名 / 包路径 / validate 摘要 / 回填前 / 回填后）；
  ② 目录状态实扫基线（总条数 / done / planned / planned 且 device_id=null / 0xx 号段）；
  ③ 未回填清单及原因（0xx 占位、第四批 8 台未产、850 待三步、第五六批无包等）；
  ④ 若回填：只改 status/device_id 两字段，改后立即跑 catalog_ingest --gate 与 catalog_ref_check.py。

> 边界：只回填「包存在且 validate FAIL 0」的 planned 条目；未产、未过闸、0xx 占位一律不动。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. `python D:\work\02\repo\tools\validate\catalog_ref_check.py` → **要求 FAIL 0**，贴输出尾部 + `CATREF_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → rc=0，贴输出 + `INGEST_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0。
4. 自证：贴「planned 且包存在的 device_id」实扫输出（空则登记 0 回填）+ 交付物字节数。

## 五、积分上限

≤ 240 积分（回填复核卡；如因 353-C 连带回填 1 台，仍按 ≤240 口径）。

## 六、红线

- 只改 `D:\work\03\`；回填只改 status/device_id，id/name/era/版本号一律不动。
- 只回填已产并过闸的包；禁止为凑数强行回填未过闸包。
- 不下载/不启动 ROM、BIOS、固件、二进制、贴图；只做清单级引用。
- git/代理/PAT/推送一律不做——收口由统筹负责。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-353-G_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段（注明剩余未回填类别）。
