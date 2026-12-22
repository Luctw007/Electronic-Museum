# TASK-367-G 完成报告

**任务**：367-G validate 全量回归复核卡（02 线），复核全量内容包 validate 无回归。
**交付物**：`docs/validate全量回归_367G.md`，实测 **2185 字节**。

**执行摘要**：复跑 `verify_all --daily --cache` 终检 → **106/106 通过、RC=0**（**97 内容包** + 9 非包步），门禁基线由 362 的 105/105（96 包）升至 106/106（97 包）。抽样 validate 实盘：atari-800xl=78、atari-400=78、amstrad-cpc464=66、manchester-baby=49，全部 PASS / FAIL 0；media:none 包维持原数、R-092 全过。执行中期 03 线并行产出 atari-800xl（TASK-368-B）落盘即 78/78 PASS、反链由 03 线同步填全，catalog_ref 始终 FAIL 0，无回归闪烁。全量 97 包 spec_version=0.2 与 schema 兼容。

**遗留/未做**：不产包、不改 validate.py；第三批四台未建 manifest 不触发 validate 回归（待用户点头）。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；开卡基线 96/105 因并行产包据实升至 97/106，非漂移。
