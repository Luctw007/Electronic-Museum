# TASK-385-H_完成报告（console batch2 序列总索引 v13 卡）

> 05 游戏机线 TASK-385-H 交付。完成日期：2026-12-10。正文字数（不含验收日志）：515。

## 一、任务与口径

本卡把 console-batch2 序列总索引滚到 v13（50 号），交付 `docs/research/console-batch2/50_console-batch2序列总索引_v13.md`。口径：以 49 号 v12（2,825 字节）为母本另存、不改旧版；纯索引不产包、不改 jsonl；S 编号以 03 线 v15 为唯一裁决，不自取；done 数实扫。

## 二、执行动作

1. 读 49 号 v12，沿用其 00–49 号逐号索引与七轮新增登记，不删改。
2. 登记本轮四卡：S351_CrayT3E 研究卡、S352_CM2 短卡、掌机谱系续_385M、键位速查卡 v10。
3. 实扫 G-HH 段确认 11 台 done（game-and-watch 至 psvita），逐台读 device_id。
4. 单列「S351/S352 选台依据」表：名单 #141 Cray T3E、#142 CM-2，均 B 档、素材百科齐。
5. 补「归属说明」：05 线承接名单 #137–#150，#134–#136 留 03 线 S305–S310，并注明此划分需统筹确认。

## 三、结论与实测

v13 为 3,472 字节，v12 仍 2,825 字节（未动）。S 段：S277/S278、S339–S352，连续无断号，未侵入 03 线 S305–S338 预留段。G-HH done 11 台不变，本轮掌机侧 0 新增。四卡登记与选台依据表两项新节均落在 v12 既有结构之后，未打乱 00–49 号原序；掌机 done 清单逐台读 device_id 复核，与 385-P 台账 v9 逐字一致。

## 四、遗留/未做

- #134–#136（GE-225 / Honeywell 800 / ICL 1900）的归属需统筹确认，本索引只作声明。
- 掌机侧本轮 0 新增，PC Engine GT（G-HH-000010）只列为观察项（见 385-M）。
- 「模拟器生态系列索引 v6→v8 收口」仍缺索引卡，与本索引无关但同属待办。

## 五、工程备注

50 号这个编号本身容易看错：它是「50_console-batch2序列总索引_v13.md」，既是第 50 号文件、又是 v13 版本，文中必须写清「本 50 号为 v13 索引文件自身，不列入序列卡编号」，否则下轮会把 50 号当成第 50 张序列卡。另一处是把选台依据写成表：只写「续 S349/S350」看不出为什么选这两台，写出名单行号与档位，下轮换人也能复核。

---

## 验收日志

```text
$ stat -c%s docs/research/console-batch2/50_console-batch2序列总索引_v13.md
  3,472 字节
$ stat -c%s docs/research/console-batch2/49_console-batch2序列总索引_v12.md
  2,825 字节（未动）
$ 实扫 G-HH done
  game-and-watch / game-boy / game-gear / game-boy-color / neo-geo-pocket-color /
  wonderswan / gba / nintendo-ds / psp / nintendo-3ds / psvita = 11 台
$ S 段：S277–S278、S339–S352（05 线）；S305–S338 预留未侵入
阈值比对：v13 > 母本（3,472 > 2,825）✅
```
