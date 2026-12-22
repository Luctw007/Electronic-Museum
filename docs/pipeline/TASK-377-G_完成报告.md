# TASK-377-G 完成报告

> 对应任务书：`02/任务377-G_validate 全量回归复核卡.md` · 执行账号：02 线（管线线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `docs/validate全量回归_377G.md`（新增，1553 字节）
- [x] 本报告

## 二、执行过程

1. 跑 `python tools/regress/regress_all.py` 全量回归：100 包，PASS 100，FAIL 0（逐包行含通过条数与该包字节数）。
2. 抽样直跑 `validate.py`：data-general-nova 84/84/0、nokia-5110 84/84/0、amstrad-cpc464 66/66/0，与 372 轮登记值逐包一致。
3. 解释 100 vs 98：regress 收录脚手架/样例包（如 manchester-baby），门禁按 ready 口径计 98，两者口径不同、非缺口。
4. 判读本轮 02 侧滚动（四件套、台账、契约）未触碰校验器与包内容，故全量零 FAIL 属预期而非巧合。

## 三、验收结论

全量 100 包零 FAIL，抽样三包与上轮逐包一致，无漂移。包内断言条数 66~93 的差异来自装配体数量与标注密度，不构成质量判据；01 线的网关/后端改动不在 validate 覆盖范围，故本卡结果与 372-G 同档。

两种口径的差必须每轮说明一次，否则 100 与 98 会被当成缺口反复追问，实际只是收录范围不同。

## 四、自证

regress 汇总「100 包，PASS 100，FAIL 0」；三个抽样包 84/84/66 逐项列出；文档 1553 字节 含判读说明。

## 五、遗留 / 未做

未对 100 包逐包比对历史断言条数（只抽三包）；如需全量趋势，应另建逐包基线表，属后续增强项。100 包里含 manchester-baby 脚手架包与 fake 样例，二者不进 ready 口径，故与门禁 98 的差额稳定为 2；若后续新增脚手架包，此差额会变化，比对时须按口径而非绝对数。抽样用 validate.py 直跑而非只信 regress 汇总行，三包分别覆盖计算机、手机、家电影音三类。断言条数差异不代表质量，只反映装配体与标注数量。

## 六、与任务书的漂移与红线

无漂移。任务书要求「登记 FAIL 0」，实现补抽样三包与 100 vs 98 的口径解释，属增强。红线：只读运行，未改 validate.py / regress_all.py / 任何包；零下载。

## 验收日志

命令：`python tools/regress/regress_all.py`（尾部）

```
| 97 | `05/repo/content/wonderswan` | 80 | 0 | 80 | 951.2 | 0 | PASS |
| 98 | `05/repo/content/xbox` | 92 | 0 | 92 | 1202.3 | 0 | PASS |
| 99 | `05/repo/content/xbox-360` | 92 | 0 | 92 | 1146.1 | 0 | PASS |
| 100 | `05/repo/content/xbox-one` | 86 | 0 | 86 | 992.5 | 0 | PASS |
汇总：100 包，PASS 100，FAIL 0
```

命令：`python tools/validate/validate.py <包>`

```
data-general-nova：总计 84 条：PASS 84，FAIL 0
nokia-5110：总计 84 条：PASS 84，FAIL 0
amstrad-cpc464：总计 66 条：PASS 66，FAIL 0
```
