# validate 全量回归复核 382G（regress_all 101 包）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-382-G（02 线）。定位：复核校验器全量回归，登记 **FAIL 0**；抽样核对单包 PASS 条数。**只读运行，不改包与校验器。**

## 一、全量回归实测

```
汇总：101 包，PASS 101，FAIL 0
```

- 逐包行示例（尾部）：`wonderswan 80/0/80`、`xbox 92/0/92`、`xbox-360 92/0/92`、`xbox-one 86/0/86`、`vhs-vcr 81/0/81`、`walkman-tpsl2 81/0/81`，全 PASS；
- 覆盖 **101** 包 > 门禁 **99** 包：差额 2 个为脚手架/样例包（`02/repo/content/manchester-baby` 49 条、`02/repo/content/test-device` 54 条），regress 全量收录但门禁按 ready 口径计；
- 与 377-G 的 100 包相比 **+1**：本轮新增 `03/repo/content/osborne-1`（TASK-378-B），PASS 84 / FAIL 0。

## 二、单包抽样（validate.py 直跑）

| 包 | 总计 / PASS / FAIL | 与 377 轮对比 |
|---|---|---|
| data-general-nova | 84 / 84 / 0 | 一致（84） |
| osborne-1（本轮新增） | 84 / 84 / 0 | 新增，无基线 |
| nokia-5110 | 84 / 84 / 0 | 一致（84） |
| amstrad-cpc464 | 66 / 66 / 0 | 一致（66） |

- 抽样覆盖「计算机 / 移动 / 第四批首包 / 本轮新包」四类，四条全 PASS，无一条 FAIL。

## 三、判读

- 全量 101 包零 FAIL，说明本轮 02 侧对四件套、台账、契约的滚动**未触碰校验器与包内容**，无副作用；
- 包内断言条数差异（49~93）源于包内装配体数量与标注密度，不构成质量差异判据；两个脚手架包 49/54 条低于内容包，属预期；
- 新增包 osborne-1 断言数 84 与同期计算机类包同档（data-general-nova / nokia-5110 均 84），说明 03 线产包已按现行模板对齐，未引入新断言缺口；
- 与门禁 108/108 的关系：regress 是"逐包直跑校验器"的独立旁证，门禁是"包 + 非包步"的聚合口径，两者数值差（101 vs 99）已解释，不构成矛盾。

## 四、遗留

- 脚手架包（manchester-baby / test-device）长期在 regress 名单内，是否纳入门禁或标注为样例，属统筹口径问题，本卡只登记不改清单；
- 0.3 schema 仍无真实用例包，regress 无法覆盖 0.3 新增字段（与 382-J 同一遗留）。
- **轮内复跑说明**：本卡执行时点 101 包；收尾复跑同一命令已变 **102 包 PASS 102 / FAIL 0**（03 线并行产出 `motorola-startac`，TASK-383-C，91/91 PASS），故 101→102 的差额同样来自轮内增量包，非回归退化。

## 五、红线自查

只读运行；未改 validate.py / regress_all.py；未改任何内容包；零联网零下载；只改 02 目录。
