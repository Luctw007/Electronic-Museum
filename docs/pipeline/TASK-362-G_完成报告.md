# TASK-362-G 完成报告（validate 全量回归复核卡）

> 任务：TASK-362-G（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/validate全量回归_362G.md`（新增，实测 **2098 字节**）：media:none 27 包清单、抽样回归结果、全量门禁结果、结论与红线自查。

## 二、验收证据（实测）

```
validate全量回归_362G.md = 2098 字节
media_hint=none 实测 27 个（26 静态 + manchester-baby 专用后端），R-092 全 PASS
validate.py 抽样：
  atari-800 → 78 条：PASS 78，FAIL 0
  atari-400 → 78 条：PASS 78，FAIL 0（并行新增包）
  amstrad-cpc464 → 66 条：PASS 66，FAIL 0
  manchester-baby → 129 条：PASS 129，FAIL 0
verify_all --daily --cache（终检）→ 105/105 通过、RC=0（96 包 + 9 非包步）
```

## 三、遗留/未做

1. 未逐包贴 94/95 包全量明细（门禁已全量覆盖，抽样 + 门禁双证）；
2. 未重做临时目录破坏法反例自测（判定逻辑未变，避免重复消耗）；
3. 未改 validate.py、schema、03/05 线包；
4. R-092 之外的新规则不在本卡范围。

## 四、漂移回写

357-G 的 94 包/103 门禁在本轮 Atari 800 入闸后变为 95 包/104 门禁；终检 03 线并行 atari-400 落盘，稳定为 96 包/105 门禁（该包 78 条全 PASS），据实回写；media:none 包数维持 27，无新增 none 包。
