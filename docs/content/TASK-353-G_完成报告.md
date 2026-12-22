# TASK-353-G 完成报告

## 一、交付物清单

- `D:\work\03\repo\docs\353G_目录回填说明v3.md`（2,956 字节，≥2,000 达标）。
- 内容含六节：完整回填范围与方法、本轮完整回填结果、与 348-N 的差异、未回填 planned 条目去向、验收命令日志、边界声明。
- 本轮回填 1 条：C-PC-000059 Amstrad CPC 464（在 353-C 中正式执行，status planned→done、device_id null→amstrad-cpc464），该包 validate FAIL 0、model_check MR-01~04 全 PASS。
- 扫描确认其余 775 条 planned 条目均无对应 content 包，无可回填候选；所有 planned 总数从 v2 的 776 降为 775，done 总数从 35 升为 36。
- 与 348-N v2 的正式差异：v2 回填 0 条、v3 回填 1 条（amstrad-cpc464），planned 总数 776→775，done 总数 35→36，其余口径一致。
- 完整扫描覆盖：计算机大类 v2 jsonl（505 行）与通讯与移动 v3 jsonl（306 行），合计 811 行，其中 planned 775 行、done 36 行。
- 回填动作严格限制为 status 与 device_id 两字段，C-PC-000059 的 id/name/era/aliases/taxonomy_path/influence/sources/research_doc 均保持原值未动，版本号未改。

## 二、正式验收命令日志与退出码

1. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → `摄取 5 文件 1583 行，错误 0`，退出码 0，`INGEST_RC=0`。
2. `python D:\work\02\repo\tools\validate\catalog_ref_check.py` → `FAIL 0`（REF-01~04 均 0），退出码 0，`CATREF_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → `结果：103/103 通过`，退出码 0，`VERIFY_RC=0`。
4. 完整自证：planned 总数 775（v2 为 776，C-PC-000059 已转 done），done 总数 36（v2 为 35），回填前后差值一致。

## 三、与任务书的漂移

无实质漂移。按任务书只回填已完成且 validate FAIL 0 的 planned 条目，本轮仅 353-C 新产的 amstrad-cpc464 满足条件，已在 353-C 中执行回填，本卡正式登记结果。扫描方法为遍历两 jsonl 全部 status=planned 行，取 device_id 与 content 目录对比，确认无其他 planned 行的 device_id 指向已存在但未回填的 content 包，故本轮新增回填 0 条。回填只改 status/device_id 两字段，未改 id/name/era/aliases/taxonomy_path/influence/sources/research_doc 等任何其他字段。BlackBerry 850 行缺失不在回填范围，维持 353-B「待登记」结论。catalog_ref_check 复验 FAIL 0，确认回填未引入引用不一致。回填顺序严格遵循「先产包过 validate → 再改 jsonl → 再跑 catalog_ref_check」三步，未出现先改目录后补包的倒置。

## 四、遗留/未做

- 775 条 planned 条目均无对应 content 包，留待所有后续批次产包后回填；其中 device_id 为 null 或 D-alloc 的条目须先由 01 线 allocate，再由 03 线产包，最后回填 status/device_id。
- BlackBerry 850（M-MP-000172）行缺失，待 01 线登记 + 03 线产包后完整回填，维持 353-B「待登记」结论，不在本卡范围。
- 本卡不 allocate、不产包、不改 id/name/era/aliases/taxonomy_path/influence/sources/research_doc 任何字段，不下载 ROM/BIOS/固件，正式收口统一由统筹负责，不做任何 git 操作。
