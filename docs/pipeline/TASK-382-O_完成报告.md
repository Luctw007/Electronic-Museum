# TASK-382-O_完成报告（第四批 allocate 规范前置卡）

> 02 管线线 TASK-382-O 交付。完成日期：2026-12-10。正文字数（不含验收日志）：525。

## 一、任务与口径

登记第四批产包 allocate 规范前置：9-entry 清单状态、三条件核对与 850 硬前置。口径：不产包、不 allocate、不改 registry、不改 03 线 jsonl。

## 二、执行动作

1. 逐台核对 9-entry 清单状态，本轮新增 osborne-1 收口（TASK-378-B）；
2. 复核 allocate 三条件（真号在册 / 反链可填 / 许可三件套可写）；
3. 核 850：`M-MP-000172` 在 registry 0 命中，C-PC-000172 / G-AC-000172 为同名序号非本机；
4. 登记进度汇总 7 done / 4 planned / 850 待补录。

## 三、结论与实测

前置文档 3258 字节。第四批实际进度为 7 包 done（含 4 包计划外并行）/ 4 台 planned / 850 待补录；内容包总数 99、门禁 108/108。osborne-1 走「03 线直接产包 + 反链同步」路径，未占 allocate 工序。

## 四、遗留/未做

850 补录闭环仍是唯一硬前置（跨轮第 8 次挂账）；4 台 planned 的 media_class 与 bios 口径需在 allocate 时逐台复判。

## 五、工程备注

- 同名序号陷阱已写明：C-PC-000172 与 G-AC-000172 存在，但都不是 850 的 M 类 id。
- 7 done 与「3 + 4」的拆法保留，可以看出计划外并行的比重。
- 本轮把「计划外并行 done」单列一列，是为了区分「按清单推进」与「插队收口」，两者风险不同。
- allocate 三条件按「id → 反链 → 许可」顺序排列，与产包实际操作顺序一致。
- 850 若长期不补录，第四批可先排其余 4 台，本卡给出了该并行路径但不代为决定。
- 本轮未做任何 id 申请或预占，02 侧对目录侧只读。
- 进度表不含时间估计，只列状态，避免与 ROADMAP 任务量估算冲突。
- 9-entry 清单的序号沿用 302-C 定案表，未因计划外包插入而重排，便于跨轮对齐。
- allocate 的本质是占号，本轮 7 个 done 包全部使用既有真号，故无占号动作。
- 若 850 补录后需 allocate，须先确认 M 类下一个可用序号，避免与既有 8 条 BlackBerry 撞号。

---

## 验收日志

```text
$ python tools/index/id_registry.py --report | tail -3
  M  通讯与移动        306 个 id
[report] 台账 1583 条 + 目录文件 0 个唯一 id
$ grep -c "M-MP-000172" docs/catalog/registry.jsonl
0
$ python tools/validate/catalog_ref_check.py | head -2
  内容包 99 个，目录条目 1583 行
$ stat -c %s docs/第四批allocate前置_382O.md
3258
```
