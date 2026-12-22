# TASK-372-G 完成报告

**任务**：372-G validate 全量回归复核卡（02 线），复核全量内容包 validate 无回归、登记 FAIL 0。
**交付物**：`docs/validate全量回归_372G.md`，实测 **2547 字节**。

**执行摘要**：复跑 `verify_all --daily --cache` 终检 → **107/107 通过、RC=0**（**98 内容包** + 9 非包步），verify_last.json total=107/passed=107/failed=[]；门禁基线由 367 的 106/106（97 包）升至 **107/107（98 包）**。catalog_ref 98 包 / 1583 行 FAIL 0；taxonomy 孤路径 0。validate 抽样实测：data-general-nova=84（本轮新增）、nokia-5110=84（本轮转 done）、atari-800xl=78、atari-400=78、amstrad-cpc464=66、manchester-baby=49（media:none，R-092 PASS），全部 PASS / FAIL 0。登记 data-general-nova 时序差：落盘初期 catalog_ref REF-02=1、verify_all 一度 106/107、RC=1，03 线补反链后归零，终检 107/107、RC=0，时序差已闭环。

**遗留/未做**：不产包、不改 validate.py；第三批四台未建 manifest 不纳入 validate（待用户点头，非回归）；抽样未覆盖全部 98 包逐包贴出（全量绿由 verify_all 背书）。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；开卡基线 97/106 因 data-general-nova 并行入闸据实升至 98/107，非漂移。
