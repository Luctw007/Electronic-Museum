# validate 全量回归复核 377G（regress_all 100 包）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-377-G（02 线）。定位：复核校验器全量回归，登记 FAIL 0；抽样核对单包 PASS 条数。**只读运行，不改包与校验器。**

## 一、全量回归实测

```
汇总：100 包，PASS 100，FAIL 0
```

- 逐包行示例（尾部）：`wonderswan 80/0/80`、`xbox 92/0/92`、`xbox-360 92/0/92`、`xbox-one 86/0/86`、`vhs-vcr 81/0/81`、`walkman-tpsl2 81/0/81` 均 PASS。
- 覆盖 100 包 > 门禁 98 包：差额为脚手架/样例包（manchester-baby 等），regress 全量收录但门禁按 ready 口径计。

## 二、单包抽样（validate.py 直跑）

| 包 | 总计 / PASS / FAIL |
|---|---|
| data-general-nova | 84 / 84 / 0 |
| nokia-5110 | 84 / 84 / 0 |
| amstrad-cpc464 | 66 / 66 / 0 |

与 372 轮登记值逐包一致（84 / 84 / 66），无漂移。

## 三、判读

- 全量 100 包零 FAIL，说明本轮 02 侧对四件套、台账、契约的滚动**未触碰校验器与包内容**，无副作用；
- 包内断言条数差异（66~93）源于包内装配体数量与标注密度，不构成质量差异判据；
- 01 线 376-B/376-C 改动集中在网关与后端，不在 validate 覆盖范围，故本卡结果与 372-G 同档属预期。

## 四、红线自查

只读运行；未改 validate.py / regress_all.py；未改任何内容包；零联网零下载；只改 02 目录。
