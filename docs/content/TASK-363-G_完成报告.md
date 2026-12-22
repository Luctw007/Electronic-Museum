# TASK-363-G 完成报告（第五六批 planned 回填续卡）

## 一、任务概述

执行 363-G：承接 358-G 的回填说明 v4，登记 363-B 已产 Atari 400 内容包并回填 done 的结果，滚动产出回填说明 v5。本卡为纯文档卡，回填动作本身已由 363-B 执行，本卡只做登记与全量复核。

## 二、交付物

- `repo/docs/363G_目录回填说明v5.md`（3651 字节，新增）。
- 本完成报告。

## 三、登记结果与自证

- 已登记回填 1 条：C-PC-000026（Atari 400）planned→done，device_id=atari-400，research_doc 挂 hall-personal-batch2/19_Atari800.md（与 Atari 800 共享研究卡）。
- 回填计数自证：两 jsonl（计算机大类 + 通讯与移动大类）合计 planned 774→773、done 37→38；实扫确认 planned 773、done 38，与 1 条回填完全吻合。
- 可回填候选实扫：遍历两 jsonl 全部 planned 行，device_id 非空 0 条、指向已存在 content 包 0 条，候选 0，无遗漏未回填对象。

## 四、与任务书漂移回写

- 任务书预估计数 planned 774→773、done 37→38，实扫一致，无漂移。
- v4 母本口径回填只动 status/device_id；本轮任务书口径增加 research_doc，已在 v5「回填动作」段标注该差异。
- 任务书描述「363-B 已产 atari-400 并回填 done」与目录实态一致，无出入。

## 五、遗留/未做

- 773 条 planned 仍无对应 content 包，未产包者继续 planned，不编造回填。
- BlackBerry 850（M-MP-000172）仍为行缺失（待登记），不在本卡回填范围。
- 未新建目录条目、未改 id/name/era、未 allocate、未产包、未下载 ROM/BIOS/固件/二进制、未做 git 操作。
