# 任务 328-L（03 线）：BlackBerry 850 补录内容侧落地预案 v1

> 编号：TASK-328-L · 所属：03 内容线 · 本轮 03 线共 20 个子任务（328-A~328-T）。
> 背景：323-K 已出案 A（补录 M-MP-000172）vs 案 B 对比并倾向案 A（待裁决），323-I 已固化 850 占位口径。本任务做案 A 落地后的内容侧六件套取用预案（占位 M-MP-000172、device_id=blackberry-850），待裁决后 05 线可直接取用。只改 03 目录，纯文档，不代裁决、不产包、不改 jsonl。

## 1. 适用账号
03 内容线执行账号（设备包/研究卡/目录/图鉴文本）。只改 `D:\work\03\`。

## 2. 前置（执行前必须读，绝对路径）
1. `D:\work\03\repo\docs\catalog\BlackBerry850补录内容侧决策推进_v1.md` —— 323-K 产物（案 A/B 对比 + 倾向案 A 母本）。
2. `D:\work\03\repo\docs\research\第四批产包装配口径卡_v1.md` —— 323-I 产物（850 占位口径母本）。
3. `D:\work\03\repo\docs\catalog\BlackBerry850补录待裁决深化卡_v1.md` —— 313-F 产物（待裁决要点母本）。

## 3. 交付物（路径列表）
- [ ] `D:\work\03\repo\docs\catalog\BlackBerry850补录内容侧落地预案_v1.md`（≥1800 字节）：①案 A 落地后六件套取用清单（encyclopedia/annotations/THIRD_PARTY/meta/runtime/目录反链，逐件来源 + 占位 M-MP-000172 + device_id=blackberry-850）；②需核实落点（年代 1999、模拟器 none 静态、research_doc=hall-phone/13_BlackBerry850.md）；③待裁决不代定案声明；④补录后回填要点。
- [ ] `D:\work\03\repo\docs\TASK-328-L_完成报告.md`。

> 边界：只出落地预案，不补录条目、不改 jsonl、不 allocate、不产包、不代裁决。

## 4. 验收（必须贴日志 + 退出码）
PowerShell 于 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → 无文件 SKIP(0)/有错 FAIL(1)，贴输出 + `INGEST_RC=0`。
3. （产包类任务才用 `--only pkg:<id>`，本任务纯文档无产包，不适用。）
4. 自证：贴交付物字节数（>1800）+ 六件套取用清单 + 占位 M-MP-000172 + 不代裁决声明行命中。

## 5. 红线
- 不下载/不启动 ROM、BIOS、二进制、模拟器；不编造史实（一律标「需核实」）；只改 03 目录。
- 只出落地预案，不补录条目、不改 jsonl、不 allocate、不产包、不代裁决；正式补录走「用户/统筹裁决 + 01 线登记」。
- 禁止低质产出；完成报告 500–600 字（不含日志块）；本任务不含 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限
≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径
`D:\work\03\repo\docs\TASK-328-L_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；不一致处以仓库实际为准并在「漂移」节回写。
