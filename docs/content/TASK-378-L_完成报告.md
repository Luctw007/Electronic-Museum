# TASK-378-L_完成报告（百科与 annotations 质检复跑 v8）

> 03 内容线 TASK-378-L 交付。完成日期：2026-12-09。正文字数（不含验收日志）：523。

## 一、任务与口径

本卡承 373L 质检复跑 v7，对 39 包做一次全量解析：`encyclopedia.md` 规模、`annotations/annotations.json` 的类型分布与引用完整性、五件套缺件情况，输出 `docs/378L_质检复跑v8.md`（10,907 字节）。判定规则沿用 `validate.py` 的 R-018（flow 须被引用）与 R-060/R-061/R-062（标记与文案长度）。

## 二、执行动作

1. 遍历 39 包的 `annotations.json`，按 `type` 分 role / flow / anim 三类计数，得 1,415 条。
2. 对每条 flow 型条目，回查 `meta.json` 的 `assemblies[]` 与 `components[]` 的 `annotations` 引用集合，未被任一方引用即记「孤儿」。
3. 逐包检查五件套路径，`assemblies/` 与 `meshes/` 两种目录名都按规范别名处理。
4. 抽 6 包跑 `validate.py`，确认 R-060~R-062 无 FAIL。

## 三、结论与实测

annotations 全量 1,415 条：role 1,000 / flow 408 / anim 7；新增包 `osborne-1` 贡献 34 条（24 role + 10 flow）。flow 孤儿 26 包 / 218 条，其中 cray-1、pdp11、data-general-nova、hp-2100 四包共 40 条，其余 22 包 178 条。五件套缺件 4 包：manchester-baby 缺 `encyclopedia.md` 且用 `meshes/`，edsac / edvac / eniac 缺 `MESHES.md`。抽检 6 包 validate 全 PASS。

## 四、遗留/未做

- flow 孤儿 218 条只登记不处置：处置要判「改 role / 补 assemblies 引用 / 删条目」三档，须先定规则再批量套，本卡不具备改写授权。
- 4 包缺件触及历史包结构，需 02 线给「历史包补件」口径，03 线不自行补写。
- 只抽检 6 包跑 validate，未全量复跑，属成本控制取舍；全量门禁已在 378-A 跑过一次。

## 五、工程备注

孤儿的定义是「单向」的：R-018 不把孤儿判 FAIL，只提示引用缺失，所以孤儿多不代表包不合格，而代表「话术写了但没挂到部件上」。v7 用 12 包抽样得 40 条，本卡改全量得 218 条，这个跳变极易被读成「孤儿暴增」。因此正文显式写明这是口径由抽样改全量，并在表里给出「四包集中 40 条 + 散布 178 条」的结构，让接棒账号一眼看出问题集中在少数包而非全面劣化。

---

## 验收日志

```text
$ python .scan_annotations.py content/
  包 39 / annotations 1,415（role 1,000 / flow 408 / anim 7）
  flow 孤儿：26 包 / 218 条（四包集中 40，散布 178）
  五件套缺件 4 包：manchester-baby(百科+meshes/) / edsac / edvac / eniac(MESHES)
$ python D:/work/02/repo/tools/validate/validate.py <抽检 6 包>
  6/6 PASS，R-060~R-062 无 FAIL
378L_质检复跑v8.md = 10,907 字节
```
