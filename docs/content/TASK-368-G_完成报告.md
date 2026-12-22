# TASK-368-G 完成报告

## 一、结论

第五六批 planned 回填续卡已完成：实扫两 jsonl 得 planned 772、done 39，较 v5 减一增一，与 368-B 的 Atari 800XL 一条回填完全吻合；新增可回填候选 0 条。本卡只登记，未改 jsonl、未改 content。

## 二、交付物

1. `repo/docs/368G_目录回填说明v6.md`（新增，8082 字节）
2. `repo/docs/TASK-368-G_完成报告.md`（本文件）

## 三、完成内容

- 用 `py -3.7` 以 `utf-8-sig` 逐行解析两 jsonl 全量 811 行、解析失败 0。计算机 v2 首行带 BOM，按 `utf-8` 直读会丢 ENIAC 并使 done 少计 1，已修正后再统计。
- 登记 C-PC-000029（Atari 800XL）：status planned→done、device_id null→atari-800xl、research_doc null→hall-personal-batch2/19_Atari800.md；其余 era/manufacturer/origin/taxonomy_path/sources/aliases/verify/influence 未动，并贴回填后整行原文备核。
- 可回填扫描用双判据：`content/<device_id>/` 目录存在，以及名称/别名归一化比对包 `meta.name`。两项命中均为 0，扫描表与结论同列。
- 纳入 368-F 核对：data-general-nova 的 6 个 gltf 已转真实网格，其目录行 C-MC-000027 原本即 done，本轮未动、未重复计数。
- 772 条未回填 planned 按厅登记分布：个人机 189、手机 167、大型机 81、PDA 68、服务器 55、工作站 52、小型机 43、寻呼机 40、超级计算机 27、固定电话 26、手持计算 15、早期计算机 9。

## 四、漂移回写

- v5 §四称候选「目录 id 多为 0xx 占位或 null」不实：772 条 planned 的 id 全为真号（十二族前缀，无 x 占位），未定的是 device_id。
- 368-A《368批次登记卡》记计算机 v2「1583 行」，实盘 505 行 / 170681 字节，两文件合计 811 行。
- v5 未拆分文件口径，v6 补为计算机 v2 planned 471 / done 34、通讯 v3 planned 301 / done 5。
- 78 PASS / 0 FAIL 沿用 368-B 记录，本卡未复跑 validate。

## 五、自证

planned 772、done 39；planned 中 device_id 非空 0、指向已存在包 0；atari-800xl 五件套加 5 个 gltf 网格齐全；两 jsonl 行数与字节数与上表一致。

## 六、遗留/未做

- 772 条 planned 全部 device_id 与 research_doc 为 null，仍无对应包，须待后续批次产包过闸后逐批回填。
- BlackBerry 850（M-MP-000172）实扫仍缺行，待 01 线登记并定案。
- Apple II（apple-ii）、Apple IIe（apple-iie）两行 done 无同名 content 包，属存量欠账，须另卡核查。
- 未复跑 validate、未下载、未 allocate、未产包、未做 git，未改 jsonl 与 content 任何字节。
- 第七批 128–150 号的目录真号与 device_id 未指派，本卡不预判，留待 01 线 allocate 定案后进入产包链路。
- 回填只覆盖已过闸的 1 条，剩余 772 条的成包与回填节奏仍受产包线与闸口进度约束，未作排期承诺。
