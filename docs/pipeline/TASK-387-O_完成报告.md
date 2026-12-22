# TASK-387-O_完成报告（第四批 allocate 规范前置卡）

> 02 管线线 TASK-387-O 交付。完成日期：2026-12-10。正文字数（不含验收日志）：547。

## 一、任务与口径

本卡登记第四批产包 allocate 规范前置清单（9-entry：清单内 3 + 计划外并行 done + 4 台 planned，另 BlackBerry 850 待补录）。口径：不产包、不 allocate、不改 registry、不建 id；基线按统筹实测一次；388-C 并行试产带来的进度变化只记时点读数，不平移为预测值、不推算门禁新数。

## 二、执行动作

①滚动 382-O 的九行清单，把基线进度更新为 8 包 done / 4 台 planned / 850 待补录（新增 motorola-startac 收口）；②核 allocate 三条件：目录 id 真号在册、反链可填、许可三件套可写；③交叉 387-Q 确认 850 的 M-MP-000172 仍 0 命中；④登记 388-C 试产 ti99-4a 为时点读数 9 done / 3 planned；⑤写明唯一硬前置与下轮复测项。

## 三、结论与实测

387O 文档实测 3821 字节（382O 3258，+563）。基线 8 done / 4 planned / 850 待补录，与 382-O 的 7 done 相比新增 motorola-startac；内容包基线 100、门禁 109/109 通过 rc=0。id_registry 台账 1583 条中仅 850 缺目录条目，为唯一硬前置；03 线「直接产包 + 反链同步填全」对真号在册设备已可绕开 02 allocate 独立闭环。

## 四、遗留/未做

850 跨轮第 9 次复核仍未入册，登记归 01 线、补录归 03 线，02 只等结果；4 台 planned 缺模拟器口径确认，allocate 时须逐台复判 media_class 与 bios；ti99-4a 目录行 status=planned、device_id=null，反链待回填，最终态标「需核实」。下轮复测 9 done 是否稳定、388-G 转产影响、包数 101 与门禁新数（由统筹复测）。未跑全量门禁、未做 git、零联网零下载。

## 五、工程备注

- 「基线进度」与「时点读数」分列：9 done 不平移成清单的预测状态，避免与 388-C 收口前状态混淆。
- allocate 三条件按「id / 反链 / 许可」逐条写，缺任一条都不产包，这是第四批的固定门槛。
- 02 侧不 allocate、不建 id：850 的 M-MP-000172 已由 343-B 裁决案 A 定案，但登记补录均不在本线。
- 把 motorola-startac 标为 387 轮增量而非第四批清单内项，保住 done 数的可复算性。

---

## 验收日志

```text
$ stat -c %s docs/第四批allocate前置_387O.md docs/第四批allocate前置_382O.md
3821   387O
3258   382O（母本未改）
$ python tools/index/id_registry.py --report | tail -1
[report] 台账 1583 条 + 目录文件 0 个唯一 id
$ grep -c 'M-MP-000172' 02/repo/docs/catalog/registry.jsonl
0      （850 仍未入册，唯一硬前置）
门禁基线（统筹实测、本轮唯一次）：109/109 通过 rc=0（2026-12-10，100 内容包 + 9 非包步）
阈值比对：基线 8 done / 4 planned；时点 9 done 不推算门禁新数  ✔
```
