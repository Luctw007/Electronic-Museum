# 任务353-B_BlackBerry850目录登记落地卡（353-B · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 353-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 348-E 的「待登记（行缺失）→ 待过闸 → 待回填」三态结论，推进 BlackBerry 850（device_id=blackberry-850）目录落地：若 348-E 之后 M-MP-000172 三步链路已齐备（01 线登记 172 + 用户/统筹点头 + 850 包产出并 validate FAIL 0），则完成回填并过闸；若三步仍未齐备，则只做复核登记，不落盘、不改 jsonl。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\research\BlackBerry850目录登记_348E.md` —— 上轮落地卡母本（三步阻塞链原文）。
2. `D:\work\03\repo\docs\research\BlackBerry850补录裁决_343B.md` —— 343-B 案 A 裁决（定案入册 M-MP-000172，device_id=blackberry-850）。
3. `D:\work\03\repo\docs\348S_通讯类目录复核v2.md` —— 850 复验行现状（M-MP-000172 行缺失、包不存在）。
4. `D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl`（只读实扫，当前 306 条、M-MP 最大号 M-MP-000171）。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\research\BlackBerry850目录落地_353B.md`（≥2000 字节）：
  ① 三步链路现状实扫表（M-MP-000172 行是否存在 / `content/blackberry-850/` 是否存在 / 是否已 validate FAIL 0）；
  ② 若三步齐备：在 `通讯与移动大类_目录_v3.jsonl` 中把 M-MP-000172 的 status 置 done、device_id 补 blackberry-850（只改这两字段，id/name/era 不动），并记录改动前后行；
  ③ 若三步未齐备：只登记「仍为待登记」，jsonl 零字节改动，写明剩余阻塞项与去向。

> 边界：正式回填必须满足 348-E 三前提，缺一不可落盘；不产包、不代点头、不改 id/name/era。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. 若回填（三步齐备）：贴 `Get-Content 'D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl' | Select-String 'M-MP-000172'` 输出（须显示 `device_id=blackberry-850`、`status=done`）。
2. 回填后必须跑 `python D:\work\02\repo\tools\validate\catalog_ref_check.py` → 要求 `FAIL 0`，贴输出尾部 + `CATREF_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → rc=0，贴输出 + `INGEST_RC=0`。
4. 若未回填：贴三步实扫输出（`Test-Path` 结果、`Select-String 'M-MP-000172'` 无输出）自证零改动，catalog_ref_check.py 仍须 `FAIL 0`。

## 五、积分上限

≤ 240 积分（本卡为登记/复核卡，不产包）。

## 六、红线

- 只改 `D:\work\03\`；回填只允许改 status/device_id 两字段，id/name/era 与版本号一律不动。
- 不下载/不随附 RIM BlackBerry 850 的固件、系统镜像或任何二进制；只做清单级引用。
- 史实无来源一律标「需核实」，不编造参数。
- 三步未齐备时禁止强行落盘；禁止为过闸伪造 validate 输出。
- git/代理/PAT/推送一律不做——收口由统筹负责。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-353-B_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、三步实扫/回填日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段。
