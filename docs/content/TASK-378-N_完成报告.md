# TASK-378-N_完成报告（通讯类目录复核 v8）

> 03 内容线 TASK-378-N 交付。完成日期：2026-12-09。正文字数（不含验收日志）：503。

## 一、任务与口径

本卡承 373N，对 `docs/catalog/通讯与移动大类_目录_v3.jsonl` 306 行做逐族复核，并交叉核对计算机大类的 done 与实物包是否配对，输出 `docs/378N_通讯类目录复核v8.md`（10,550 字节）。口径是「目录行 + 实物包」双向对齐：目录标 done 必须有 `content/<device_id>/`，有包也必须有 done 行。

## 二、执行动作

1. 以 `utf-8-sig` 读入 jsonl（文件带 BOM），按 `code` 前缀族统计行数与状态分布。
2. 逐族核对满编情况：M-MP 族满编至 000171，共 171 行，确认 **M-MP-000172（BlackBerry 850）不存在**。
3. 扫 BlackBerry 同族 8 条，全部 `status: planned`、`device_id: null`。
4. 转到计算机大类，找 done 但无包的行，得 2 条：apple-ii（C-PC-000002）与 apple-iie（C-PC-000208）。

## 三、结论与实测

通讯类 306 行状态分布与 v7 一致，无新增 done；BlackBerry 850 缺行问题本轮确认存在且未解决，8 条同族条目全部停在 planned。计算机侧 done 41 条中 2 条无对应包，属「目录先标完成、实物未产」的历史欠账。两族合计 done 41 / planned 770，与 378-A 基线一致。

## 四、遗留/未做

- BlackBerry 850 缺行需 01 线在目录登记层补 M-MP-000172，并等用户点头，03 线无 allocate 权限。
- apple-ii 与 apple-iie 两条 done 缺包，要么补产包，要么把状态退回 planned，属定案级决策，本卡只登记。
- 只核对 done 与包的双向配对，未核对 planned 行的 `research_doc` 是否存在，该项在 378-G 单独处理。

## 五、工程备注

复核初稿把 BlackBerry 同族条目写成「7 条 …… 实为 8 条」这种自我修正句式，读者要读两遍才知道结论是 8。这类「先错后改」的写法在复核文档里是负资产：下一轮 grep 到「7 条」就可能直接引用错值。改为一次性写清「8 条，全部 planned」后，正文再无歧义。复核类文档的第一要求是可被机器引用，不是展示思考过程。

---

## 验收日志

```text
$ python .scan_catalog.py docs/catalog/通讯与移动大类_目录_v3.jsonl
  行 306 / done 6 / planned 300
  M-MP 族 171 行，满编至 M-MP-000171
  M-MP-000172 不存在
  BlackBerry 同族 8 条，全部 planned / device_id null
$ python .scan_catalog.py docs/catalog/计算机大类_目录_v2.jsonl
  行 505 / done 35 / planned 470
  done 无包 2 条：C-PC-000002 apple-ii、C-PC-000208 apple-iie
378N_通讯类目录复核v8.md = 10,550 字节
```
