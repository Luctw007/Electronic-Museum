# TASK-368-L 完成报告

> 03 线 · 百科与 annotations 质检复跑 v6 · 2026-12-08

## 一、完成情况

本卡按任务书抽样复跑 10 包 validate，结果为全部 PASS、退出码 0、FAIL 总数 0；10 包检查条数依次为 66、72、93、84、78、78、78、78、78、84。百科汉字数按正则 `[\u4e00-\u9fff]` 实测，10 包均达到 2500 参考线：atari-800xl 2678、pdp11 2579、atari-400 2563、atari-800 2561、nokia-3310 2548、pdp8 2546、amstrad-cpc464 2505、data-general-nova 2503、cray-1 2502、eniac 2643。annotations 未定标记 10 包全为 0；百科未定标记仅「需核实」一项，共 55 条，属红线要求的合规标注。交付《368L_质检复跑v6.md》10187 字节。全部命令仅用 py 3.7 与 02 线 validate.py，路径走 UNC，未触碰 content 包正文。

统计口径说明：汉字数按正则逐字符计数；孤儿指 annotations.json 已有定义、但 meta.json 各节点 annotations 数组未回填引用的 id；未定标记统计需核实、待核实、待定、TBD、TODO 五类。该口径复现了 v5 的 cray-1 十条、pdp11 八条，说明可对齐。

## 二、关键结果

最低字数为 cray-1 的 2502，最高为 atari-800xl 的 2678；检查项最多为 eniac 93 条，最少为 amstrad-cpc464 66 条。cray-1 与 pdp11 的 validate 条数、字数、未定标记、孤儿数均与 v5 完全一致，无回归。atari-400 由 v5 的 2418 增至 2563，已越过参考线。新增两包中，atari-800xl 结构为 whole 加五个装配、标注 29 条（role 16、flow 13），flow 全部回填，孤儿 0，可作整改样板；data-general-nova 结构为 whole 加六个装配、标注 47 条（role 36、flow 11），十一条 flow 的 target 均合法但未回填，形成孤儿。两包的 glTF、MESHES、THIRD_PARTY 均齐全，未发现缺件或损坏。

## 三、漂移回写

1. atari-400 在 v5 实测 2418 汉字未达标，本轮实测 2563，已补齐 145 字，与任务书「后补至 2563」一致，体量遗留闭合。
2. atari-800xl 实测 validate 78 PASS、百科 2678 汉字，符合预期 78 条与不低于 2500 字；data-general-nova 实测 84 PASS，符合预期。
3. 任务书未预告 data-general-nova 存在 flow 孤儿，实测 11 条，已作为新增项登记。

## 四、遗留/未做

1. flow 孤儿未整改：cray-1 10 条、pdp11 8 条（与 v5 一致）、data-general-nova 11 条（本轮新增），均为「有定义、未被 meta 回填引用」，待对应产包批次补引用；本卡只登记不改包。
2. data-general-nova 百科 2503 汉字，仅超线 3 字，余量过小，建议后续加固。
3. 未执行 verify_all 全量闸口，未做任何 git 操作，未改 jsonl，未 allocate，未下载任何资源；按红线与分工由统筹负责。
4. 本轮仅抽样 10 包，未覆盖全部 37 个内容包。
