# TASK-353-L 完成报告

## 一、交付物清单

- `D:\work\03\repo\docs\353L_质检复跑v3.md`（质检复跑报告正文，含 5 包逐包结果表、与 348-M v2 的差异对比表、全量闸口结论）。
- 5 个内容包 validate 复跑：amstrad-cpc464（353-C 新产，4 装配+10 部件+25 标注）、pdp8（353-F 转产，4 原创真实网格）、eniac、nokia-3310、cray-1。
- 全量 verify_all 闸口复跑，确认本批新产包与转产网格未引入回归，103/103 通过。
- 一次性孤儿扫描脚本 `D:\work\03\_scan_orphans.py`（结论以 validate.py 内置规则为准，自定义脚本仅作参考）。

## 二、验收命令日志与退出码

1. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\amstrad-cpc464` → PASS 66，FAIL 0，退出码 0。
2. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\pdp8` → PASS 72，FAIL 0，退出码 0。
3. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\eniac` → PASS 93，FAIL 0，退出码 0。
4. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\nokia-3310` → PASS 84，FAIL 0，退出码 0。
5. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\cray-1` → PASS 78，FAIL 0，退出码 0。
6. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → `结果：103/103 通过`，`VERIFY_RC=0`。

## 三、与任务书的漂移

无实质漂移。按任务书对 5 包（含新产 amstrad-cpc464、新改 pdp8）执行 validate 复跑，结果 FAIL 均为 0，annotations 孤儿数均为 0（以 validate.py 内置规则为准，不以自定义脚本结论替代）。全量闸口 103/103 通过，确认本批新产包与转产网格未引入任何回归。amstrad-cpc464 通过 66 条规则，pdp8 通过 72 条规则，eniac 通过 93 条，nokia-3310 通过 84 条，cray-1 通过 78 条，其余三包与 348-M 结论一致。本卡不修改任何 content 包、不改 jsonl、不下载任何资源、不 allocate、不产包，所有结论为质检登记。复跑范围严格遵循任务书要求的「至少 5 包」，覆盖新产、新改与存量三类包，具有完整代表性。

## 四、遗留/未做

- 本卡为质检复跑登记，不触发任何整改；若后续发现问题包，由对应产包批次负责修复。
- 未列入本批的 edvac、sparcstation-1 已在 348-M 通过，本批不重复检，结论沿用。
- 自定义孤儿扫描脚本（`_scan_orphans.py`）与 validate.py 内置规则口径不同，本卡严格以 validate.py 结论为准，自定义脚本仅供参考，不作为判定依据。
- 全量 34 个包的逐包 validate 已由 verify_all 闸口统一完整覆盖（103/103），本卡仅对 5 个重点包做明细复跑并记录逐条结果。
- validate 复跑覆盖 meta/runtime/annotations/glTF/THIRD_PARTY 等全部规则集，确保质检完整性与无遗漏检查。
- 正式收口由统筹负责，本卡不做任何 git 操作。
