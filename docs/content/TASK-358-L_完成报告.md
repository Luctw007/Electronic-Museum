# TASK-358-L 完成报告

## 一、交付物清单

- `\\LUCTW\work\03\repo\docs\358L_质检复跑v4.md`（新增，4526 字节）。正文沿用 353-L v3 节结构，共五节：复核范围与方法、复核结果、与 v3 差异、结论、边界声明。
- 7 包 validate 复跑：amstrad-cpc464、pdp8、eniac、nokia-3310、cray-1（沿用 v3 清单）与 atari-800（358-B 新产）、pdp11（358-F 网格转产），全部 FAIL 0、退出码 0。
- 百科汉字数内联统计（正则 `[\u4e00-\u9fff]`）与 annotations 孤儿/未定标记核查，检出 cray-1、pdp11 的 flow 孤儿。

本卡执行环境无 D: 盘，全部命令改用 UNC 路径直传脚本：校验器 `\\LUCTW\work\02\repo\tools\validate\validate.py`，解释器 `C:\Users\L\.trae-cn\tools\py312\python.exe`；`_scan_orphans.py` 硬编码 D: 已在内联脚本中改写为 UNC 后复现孤儿口径。

7 包百科汉字数依次为 2505、2546、2643、2548、2502、2561、2579，均达内容体量下限；validate 通过条数依次为 66、72、93、84、78、78、78，无一条 FAIL。annotations 未定标记（需核实/TBD/TODO 等）经 R-060 判定全部为 0。

## 二、验收命令日志与退出码

```
amstrad-cpc464 | exit=0 | 总计 66 条：PASS 66，FAIL 0
pdp8           | exit=0 | 总计 72 条：PASS 72，FAIL 0
eniac          | exit=0 | 总计 93 条：PASS 93，FAIL 0
nokia-3310     | exit=0 | 总计 84 条：PASS 84，FAIL 0
cray-1         | exit=0 | 总计 78 条：PASS 78，FAIL 0
atari-800      | exit=0 | 总计 78 条：PASS 78，FAIL 0
pdp11          | exit=0 | 总计 78 条：PASS 78，FAIL 0
字节数：(Get-Item '\\LUCTW\work\03\repo\docs\358L_质检复跑v4.md').Length = 4526
```

## 三、与任务书的漂移

抽样口径严格按任务书执行：v3 五包清单加 atari-800、pdp11，共 7 包，validate 抽样 FAIL 0 达成，字节数 4526 已在日志块自证。唯孤儿口径存在漂移：任务卡要求改用 `_scan_orphans.py` 口径（「annotations.json 有定义、meta.json 未引用」）后，检出 cray-1 10 条、pdp11 8 条 flow 类讲解标注，其 target 均指向合法节点、仅未回填到目标节点的 annotations 数组，与 v3 所记「孤儿 0」不一致，已在 v4 正文第三节回写说明并给出逐条 id。其余（百科汉字数、未定标记）与任务书无漂移。

## 四、遗留/未做

- cray-1（10 条）与 pdp11（8 条）flow 孤儿共 18 条未整改：本卡红线为只跑校验不改包，补引用整改交由对应产包批次（358-B、358-F）或统筹安排。
- 全量闸口 verify_all 未执行；git、镜像、门禁收口由统筹负责，本卡不做任何 git 操作。
- 未修改任何 content 包、未改 jsonl、未下载 ROM/BIOS/二进制/贴图。
- 百科正文「需核实」标记（amstrad-cpc464 8 处、atari-800 13 处、eniac 1 处、nokia-3310 1 处）为无来源史实的合规标记，非缺陷，本卡未处理，留统筹核对来源。
- pdp11 为本轮 358-F 网格转产新包、atari-800 为 358-B 新产包，其百科与 annotations 均通过 validate，孤儿项属转产/新产时的引用回填遗漏，建议纳入对应批次整改清单一并处理。
