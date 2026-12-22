# TASK-387-Q_完成报告（registry 缺条目复核卡）

> 02 管线线 TASK-387-Q 交付。完成日期：2026-12-10。正文字数（不含验收日志）：563。

## 一、任务与口径

本卡复核 registry 缺条目状态，重点核对 BlackBerry 850（M-MP-000172）是否已入 registry。口径：只读统计，不改 registry.jsonl 与任何目录 jsonl；02 线无写入权；不跑 verify_all；388-C 并行产包对 registry 计数的影响只记时点读数，不推算门禁新数。

## 二、执行动作

①wc -l 核 registry.jsonl 得 1583 行；②grep 核 blackberry 0 命中、M-MP-000172 精确 0 命中、ti99 0 命中；③列大类码 148+505+0+421+306+203+0 = 1583 闭合；④核 03 目录 v3 jsonl 306 行内 8 条 BlackBerry 无 850；⑤复核 C-PC-000172 / G-AC-000172 同序号异类条目不构成证据；⑥登记状态链与下轮复测项。

## 三、结论与实测

387Q 文档实测 3260 字节（382Q 2454，+806）。registry 1583 条、850 零命中，状态与 382-Q 一致，为 343-B 裁决案 A 之后第 9 次挂账。本续跑时点 388-C 产包使内容包 100→101，但 ti99-4a 的目录行 C-PC-000063 已在 C 类 505 条内（status=planned、device_id=null），不新增目录 id，registry 1583 不受影响。

## 四、遗留/未做

登记归 01 线、补录归 03 线，02 线只读复核无写入权；850 为第四批 allocate 唯一硬前置（387-O），未补录前无法产包、无法反链，但不影响门禁 109/109（与 850 无关）。定性为流程阻塞而非技术缺陷。下轮复测 850 是否跨线联办闭环、388-C 反链回填后 registry 是否仍 1583。未跑全量门禁、未做 git、零联网零下载。

## 五、工程备注

- 「blackberry 0 命中」与「M-MP-000172 精确 0 命中」双检索并列，避免别名或大小写造成漏判。
- 同序号异类条目 C-PC-000172 / G-AC-000172 显式排除，防止误读成「850 已入册」。
- 状态链按轮次列到 387-Q，保留挂账次数线索，便于统筹识别长期未闭环项。
- 包数 100→101 的时点读数不新增目录 id，registry 计数闭合理由写清，避免下轮误以为漏登记。
- 未改 registry.jsonl、未改目录 jsonl；只读统计。
- grep 用 -ci 与 -c 两种形式分别核别名与精确 id，避免大小写或子串造成漏判。
- 850 的定性写「流程阻塞」而非「技术缺陷」：id 已定案、预案已备，缺的是一次跨线登记动作。

---

## 验收日志

```text
$ stat -c %s docs/registry缺条目复核_387Q.md docs/registry缺条目复核_382Q.md
3260   387Q
2454   382Q（母本未改）
$ wc -l docs/catalog/registry.jsonl && grep -ci blackberry docs/catalog/registry.jsonl && grep -c M-MP-000172 docs/catalog/registry.jsonl
1583 / 0 / 0
$ python tools/index/id_registry.py --report | grep 台账
[report] 台账 1583 条 + 目录文件 0 个唯一 id
门禁基线（统筹实测、本轮唯一次）：109/109 通过 rc=0（2026-12-10，100 内容包 + 9 非包步）
阈值比对：1583 条 / 850 零命中；101 包为时点读数，registry 不变  ✔
```
