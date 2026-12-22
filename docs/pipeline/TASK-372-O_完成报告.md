# TASK-372-O 完成报告

**任务**：372-O 第四批 allocate 规范前置卡（02 线），登记第四批产包 allocate 前置。
**交付物**：`docs/第四批allocate前置_372O.md`，实测 **4655 字节**。

**执行摘要**：滚动 367-O，目录位表 9-entry allocate 清单实测 **3 done + 6 planned**（amstrad-cpc464 / atari-800 / nokia-5110 done，nokia-5110 本轮由 planned 转入 done、validate 84/84；motorola-startac / manchester-mark-1 / ibm-701 / osborne-1 / ti-99-4a / palm-iii planned），9 台真号全部在册、无回退；BlackBerry 850（M-MP-000172）仍 0 命中、待 01 登记 + 03 补录。「计划外并行产包登记」更新为三台：**atari-400**（363-B）、**atari-800xl**（368-B）、**data-general-nova**（183-A 生产、368-F 网格转产、本轮入闸，C-MC-000027），均不在 9-entry 清单内、已 done、反链由 03 线填全、catalog_ref FAIL 0。allocate 结论：第四批无需 allocate，全量终检 98 包。

**遗留/未做**：不 allocate、不改 registry/jsonl、不代 01/03 线登记；6 台 planned 产包与 850 补录待后续轮次；计划外并行包是否纳入 allocate 清单口径由统筹裁决，本线只登记。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；任务书目标写「已产 4 台，剩余 5 台」，实测 9-entry 清单为 **3 done + 6 planned**（计划外并行包不计入清单）——已据实登记并单列计划外三台，差异属第四批计数口径，已在报告回写，未擅自改清单。
