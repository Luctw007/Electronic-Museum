# TASK-357-G 完成报告（validate 全量回归复核卡）

> 任务：TASK-357-G（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/validate全量回归_357G.md`（新增，实测 **2104 字节**）：media:none 27 包全量清单、两类合法形态、抽样回归结果、全量门禁结果、结论与红线自查。

## 二、验收证据（实测）

```
validate全量回归_357G.md = 2104 字节
media_hint=none 包实测 27 个（26 静态 none + manchester-baby 专用后端），R-092 全 PASS
validate.py 抽样：
  amstrad-cpc464 → 总计 66 条：PASS 66，FAIL 0
  manchester-baby → 总计 129 条：PASS 129，FAIL 0（含 R-092 PASS）
verify_all --daily --cache → 103/103 通过、RC=0（94 包 + 9 非包步）
```

## 三、遗留/未做

1. 未逐包贴出 94 包全量明细（门禁已全量覆盖，抽样 + 门禁双证）；
2. 未重做 352-G 的临时目录破坏法反例自测（判定逻辑未变，避免重复消耗）；
3. 未改 validate.py 判定逻辑、未改 schema、未改 03/05 线包；
4. R-092 之外的新规则不在本卡范围。

## 四、漂移回写

352-G 记录的 93 包/102 门禁在 amstrad-cpc464 入闸后已变为 94 包/103 门禁，本卡按实测回写；media:none 包数维持 27，无新增 none 包。
