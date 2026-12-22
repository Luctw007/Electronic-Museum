# TASK-382-Q_完成报告（registry 缺条目复核卡）

> 02 管线线 TASK-382-Q 交付。完成日期：2026-12-10。正文字数（不含验收日志）：504。

## 一、任务与口径

复核 registry 缺条目状态，重点核对 BlackBerry 850（M-MP-000172）是否已入 registry。口径：只读统计，不改 registry.jsonl、不改目录 jsonl；同名序号必须排除。

## 二、执行动作

1. 数 registry 行数得 1583；
2. 关键字 `blackberry` 与精确 `M-MP-000172` 双检索，均 0 命中；
3. 核对同序号条目 C-PC-000172 / G-AC-000172，确认非 850；
4. 复核通讯目录 306 行内 8 条 BlackBerry 型号，确认无 850。

## 三、结论与实测

复核文档 2454 字节。registry 1583 条、850 零命中，状态与 377-Q 一致；大类码合计 1583 与行数相等，说明「零命中」不是统计口径错误而是真缺条目。

## 四、遗留/未做

850 登记归 01 线、补录归 03 线，02 线无写入权；跨轮第 8 次挂账，建议统筹列为跨线联办项。

## 五、工程备注

- 双检索（模糊 + 精确）是必要动作：只查 blackberry 会漏掉用 id 登记的情况，只查 id 会漏别名。
- 同序号陷阱单独成段，避免「000172 存在即已入册」的误判。
- 本轮特别强调「零增长」：包数增 1 而 registry 仍 1583，说明新增包用的是既有目录行，不涉及 id 申请。
- 850 的影响面已收敛到第四批一处，不影响门禁，这一点每轮都要重申以免被高估。
- 文档不重复描述 850 的历史规格，只保留状态链表，历史细节留在 343 系列文档中。
- 若 850 补录落地，本卡的 M 类计数将由 306 变 307，需同轮更新。
- 本轮未做任何写入动作，registry 与目录均为只读打开。
- registry 每行只有 id / name / category / batch / source_file 五个键，name 多为空，故按名称检索不可靠。
- source_file 记录源码行号，可回溯到对应目录 jsonl，是核对缺条目的主要线索。
- 850 的 device_id 已在 343-B 定案，缺的是目录行与台账行两条记录，而非命名分歧。

---

## 验收日志

```text
$ wc -l docs/catalog/registry.jsonl
1583 docs/catalog/registry.jsonl
$ grep -ci "blackberry" docs/catalog/registry.jsonl
0
$ grep -c "M-MP-000172" docs/catalog/registry.jsonl
0
$ stat -c %s docs/registry缺条目复核_382Q.md
2454
```
