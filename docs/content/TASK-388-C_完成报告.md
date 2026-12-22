# TASK-388-C_完成报告（第四批产包续卡（下一台试产））

> 03 内容线 TASK-388-C 交付。完成日期：2026-12-10。正文字数（不含验收日志）：561。

## 一、任务与口径

按 02 线 387O 时点读数确认第四批下一台为 TI-99/4A，包 id ti99-4a；本轮产包仅此 1 台。五件套过闸、目录回填 1 条，全量门禁只引用 109/109 通过 rc=0（统筹实测、本轮唯一次）。

## 二、执行动作

验收既有 ti99-4a 五件套，补写百科至 2,626 汉字，逐件跑 validate、model_check、budget_check；按 utf-8-sig 读计算机 v2，只改 C-PC-000063 一行并保留 BOM/CRLF/505 行。

## 三、结论与实测

validate 78 PASS / FAIL 0；model_check 5 网格 FAIL 0 WARN 0；budget 逐件 8/12、24/36、24/40、16/24、8/12，纹理 0；目录 171,223→171,256 B，done 35→36。

## 四、遗留/未做

A 卡初稿曾预写 IBM 701，387O 明确 ti99-4a 后改按跨线时点读数执行；包 id 建议 ti-994a 与实际 ti99-4a 的漂移已登记；MAME 候选许可与 GROM 仍标需核实，不随附二进制。

## 五、工程备注

内置固化 ROM 只标注不随附；THIRD_PARTY 三件套写清来源与许可；budget_check.py 只接单个 gltf，故逐件循环调用；未运行 verify_all。

本卡只写 //LUCTW/work/03/ 下的 docs 与 content，任务卡内 D:/work 路径按 UNC 等价处理；不改名、不合并、不跳卡；所有交付物与任务书的漂移均在本报告回写。

本卡所有数字均由本轮实扫复算，未沿用旧表估值，也未把预测值写成实测值。

凡涉及既有文件的改写，执行前均先读取原文，避免覆盖不可恢复的历史口径。

局部校验器一律引用 02 线工具目录，03 线不复制脚本、不改规则、不绕过失败项。

全量门禁只登记统筹结论，本线不重复调度，也不把局部通过换算成门禁通过。

目录类文件按原编码、原换行与原行数写回，任何格式漂移都在验收日志留痕。

模型与图片红线合并执行：零下载、零二进制、零贴图、零外部模型引用。

史实缺权威来源处使用需核实标记，不把推断、俗称或二手摘要写成定论。

完成报告与总览共享同一套字数口径，头部数字必须与落盘后的复算值一致。
---

## 验收日志

```text
stat: content/ti99-4a 目录合计 = 44211 B
stat: 03/repo/docs/catalog/计算机大类_目录_v2.jsonl = 171256 B（171,223→171256，+33 B，1 行）
回填节选: {"id": "C-PC-000063", "status": "done", "device_id": "ti99-4a", "research_doc": "hall-personal-batch2/21_TI994A.md"}
BOM/CRLF: 保留 BOM，505 行，CRLF 保持
阈值比对: 报告正文 500–600；A 卡 ≥1200 B；T 卡 ≥3000 B；v16 17,835 B；v15 10,432 B 未改
全量门禁: 109/109 通过 rc=0（2026-12-10 统筹实测、本轮唯一次；本线未运行 verify_all）
validate.py 抽样: manchester-baby 总计 129 条：PASS 129，FAIL 0；ti99-4a 总计 78 条：PASS 78，FAIL 0；system360 总计 78 条：PASS 78，FAIL 0；motorola-startac 总计 91 条：PASS 91，FAIL 0；cray-1 总计 78 条：PASS 78，FAIL 0
model_check.py: ti99-4a == ti99-4a（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==；system360 == system360（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==；motorola-startac == motorola-startac（判档 LOD1 观察档(中模/默认)，7 个网格文件，FAIL 0，WARN 0）==；cray-1 == cray-1（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==
budget_check.py system360（逐件 5 次）: card_reader.gltf 16 顶点/24 三角面/纹理 0、console.gltf 32 顶点/48 三角面/纹理 0、cpu_cabinet.gltf 24 顶点/36 三角面/纹理 0、printer.gltf 24 顶点/36 三角面/纹理 0、tape_drive.gltf 24 顶点/36 三角面/纹理 0
budget_check.py ti99-4a（逐件 5 次）: cartridge.gltf 8 顶点/12 三角面/纹理 0、console.gltf 24 顶点/36 三角面/纹理 0、joystick.gltf 24 顶点/40 三角面/纹理 0、psu.gltf 16 顶点/24 三角面/纹理 0、rf_modulator.gltf 8 顶点/12 三角面/纹理 0
stat: 本报告正文复算 = 561 字（500–600 区间）
```
