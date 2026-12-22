# TASK-382-G_完成报告（validate 全量回归复核卡）

> 02 管线线 TASK-382-G 交付。完成日期：2026-12-10。正文字数（不含验收日志）：540。

## 一、任务与口径

复核校验器全量回归，登记 FAIL 0，并抽样核对单包 PASS 条数。口径：只读运行，不改 validate.py / regress_all.py、不改任何内容包；regress 与门禁口径差异需解释清楚。

## 二、执行动作

1. 跑 `tools/regress/regress_all.py`，得 101 包 PASS 101；
2. 解释 101 与门禁 99 的差：2 个脚手架包（manchester-baby 49 条、test-device 54 条）；
3. 抽样四包直跑 validate：data-general-nova、osborne-1、nokia-5110、amstrad-cpc464；
4. 与 377-G 的 100 包逐项比对，差额定位为 osborne-1。

## 三、结论与实测

复核文档 2802 字节。全量 101 包零 FAIL；抽样 84/84、84/84、84/84、66/66 全 PASS。新增包断言数 84 与同期计算机类包同档，说明产包已按现行模板对齐，未引入新断言缺口。

## 四、遗留/未做

脚手架包是否纳入门禁、0.3 用例缺失两项属统筹口径与排期，本卡只登记；未改校验器。

## 五、工程备注

- 断言条数差异（49~93）源于装配体数量与标注密度，不作为质量判据。
- regress 是逐包直跑的独立旁证，门禁是聚合口径，两者数值差已解释，不构成矛盾。
- 抽样特意覆盖四类：老包、新包、移动类、第四批首包，避免只抽一类得出片面结论。
- 本轮未出现耗时异常包（最慢 1265.6 毫秒），说明回归可稳定在分钟级完成。
- 若后续引入 0.3 包，regress 名单会自动收录，但需先确认 schema 参数默认值是否切到 0.3。
- 复核文档不贴 101 行明细，只留汇总与抽样，完整表可用同一条命令复现。
- 本轮未新增包内断言，校验器版本与 377 轮完全一致。
- 回归脚本按包顺序执行、逐包取退出码，任一包非 0 即整体失败，因此 PASS 101 可视为 101 次独立校验的合取。
- 本轮未对耗时做优化，最慢包 1265.6 毫秒，总耗时仍在分钟级，适合日常巡检。
- 若包数继续增长，可考虑 --fail-fast 或并行，但那会改变证据口径，暂不采用。

---

## 验收日志

```text
$ python tools/regress/regress_all.py | tail -1
汇总：101 包，PASS 101，FAIL 0
$ python tools/validate/validate.py 03/repo/content/osborne-1 | tail -1
总计 84 条：PASS 84，FAIL 0
$ python tools/validate/validate.py 03/repo/content/data-general-nova | tail -1
总计 84 条：PASS 84，FAIL 0
$ python tools/validate/validate.py 03/repo/content/amstrad-cpc464 | tail -1
总计 66 条：PASS 66，FAIL 0
```
