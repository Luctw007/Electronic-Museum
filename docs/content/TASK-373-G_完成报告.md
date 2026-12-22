# TASK-373-G 完成报告

## 一、交付与结果

已完成 TASK-373-G，交付《373G_目录回填说明v7.md》。以 py -3.7、utf-8-sig 只读实扫两个目录 jsonl：记录 811 行、解析失败 0；planned 771、done 40，其中计算机 v2 为 planned 471 / done 34，通讯 v3 为 planned 300 / done 6，与任务书预期（772→771、39→40、301→300、5→6）完全一致。本轮回填 1 条：M-MP-000016 Nokia 5110 由 planned 转 done，device_id=nokia-5110，research_doc=hall-phone/10_Nokia5110.md，该行由 373-B 写入，本卡只登记、未改 jsonl。M-MP-000016 属手机厅功能机，回填后手机厅 planned 由 167 降至 166。planned 中 device_id 非空 0 条、指向已存在包 0 条、名称别名命中 0 条，可回填候选 0。两文件实扫 170681 B / 102850 B，content 实存包 38 个，与 done 40 行相差 2 行（Apple II、Apple IIe 存量欠账，本轮未新增也未清偿）。文档含范围与方法、本轮回填结果、候选扫描、与 v6 差异表、未回填 771 条去向、验收证据与边界声明。同步核对 373-F：C-MC-000046 原本即 done，其 hp-2100 六网格已为 16 顶点真实网格，未重复计数。全程未改 content、未改 jsonl、未 allocate、未下载、未做 git。本次仅新增两份文档。

## 二、漂移回写

1. v6 记 content 包目录 37 个，本轮实扫 38（新增 nokia-5110）；v6 记 planned 手机厅 167 条，本轮 166，即回填消账。
2. 新增证据项：nokia-5110 六个 glTF 的 generator 仍为「TASK-173B placeholder box」（8 顶点单位盒），MESHES.md 自述占位；validate 84 PASS 不拦占位网格，故「已过闸」不等于网格已真实化，已在 v7 §六.5 登记观察。
3. 闸口口径细化：v6 只记 validate 的 PASS/FAIL，本卡增记各包 glTF 的 generator 与顶点数，用于区分占位盒与真实网格；回填判定仍只按原三条条件，观察项不改变结论。

## 三、遗留 / 未做

1. 771 条 planned 未回填，全部 device_id 与 research_doc 为 null、无对应包，须后续产包过闸后另批回填；其中个人机 189、手机 166、大型机 81 三条占近半，缺口集中在第七批与 850。
2. nokia-5110 六网格仍为占位盒，需另开与 373-F 同类转产卡；本卡未改包。
3. Apple II（apple-ii）、Apple IIe（apple-iie）两行 done 但无包，存量欠账未清偿。
4. BlackBerry 850（M-MP-000172）仍缺行，待 01 线登记定案。
5. 第七批 128–150 号未 allocate，本卡不预写、不指派。
6. 未复跑 validate（沿用 373-B 的 84 PASS 记录），未跑 verify_all；门禁、镜像与 git 收口由统筹负责。
7. 未复核 nokia-5110 的百科、annotations、THIRD_PARTY 内容质量，只核文件存在与字节数，质检结论以 373-L 为准。
