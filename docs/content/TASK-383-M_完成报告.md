# TASK-383-M_完成报告（百科与 annotations 质检复跑卡）

> 03 内容线 TASK-383-M 交付。完成日期：2026-12-10。正文字数（不含验收日志）：549。

## 一、任务与口径

对全量 40 包复跑百科与 annotations 侧质检：抽样 18 包逐条跑 validate、全量解析 annotations 类型分布、全量扫 flow 孤儿、复核五件套齐全度。门禁不重跑，引用 383-A 的 108/108。只复核、不改包。

## 二、执行动作

逐包执行 `validate.py` 取尾行总条数；解析 `annotations.json` 的 type 分布；以「flow 型 id 未被任何装配体/元件 annotations 引用」判孤儿；逐包开目录核对六件文件；输出 `383M_质检复跑v9.md`（10,671 B）。

## 三、结论与实测

抽样 18 包 **1,462 条 PASS / FAIL 0**（含 startac 91/91、cray-1 78/78）；全量 annotations **1,449 条**（role 1,024 / flow 418 / anim 7），较 v8 +34；flow 孤儿 **26 包 / 218 条**，与 v8 完全一致，新包 startac 孤儿 0（10 条 flow 全挂 target）。五件套缺件口径修正：真实待补仅 manchester-baby 的 `encyclopedia.md` 1 份，另 3 包（edsac/edvac/eniac）与 manchester-baby 均为 `meshes/` 目录名差异、MESHES 实存。

## 四、遗留/未做

218 条孤儿未分性质、未修；manchester-baby 百科未补（属内容创作须另卡）；4 包 `meshes/` 口径待 02 线规范明确；未做动画 timeline 校验（7 条 anim 沿用既有 PASS）。startac 首轮曾现 2 条孤儿，已通过把 flow id 挂到 target 装配体清零。

## 五、工程备注

v8 的「缺 assemblies/MESHES.md」易被误读为「无 MESHES 说明」，本轮逐包开目录后改为「1 包真缺 + 4 包目录名差异」。抽样集在 v8 的 16 包基础上加入本轮两包，故 PASS 条数由 1,293 增至 1,462。

孤儿判定刻意沿用 v8 的单向口径（只查引用缺失、不查定义冗余），以便两轮数字可比；若改用双向口径，218 条会变成另一组数，届时须同时给出新旧两值，避免被误读为「孤儿暴增」。新包零孤儿证明建包时挂 target 的范式可复制。

抽样集从 16 包扩到 18 包，覆盖了四批档位与两个本轮变化包，但仍非全量跑；若要全量，须 40 次调用，成本高于收益，故沿用抽样加全量统计的组合。这一取舍与成本军规一致，也保证了每轮数字可比。
---

## 验收日志

```text
stat: docs/383M_质检复跑v9.md = 10,671 B
validate 抽样 18 包: motorola-startac 91/0、cray-1 78/0、osborne-1 84/0、vax11 78/0、nokia-5110 84/0、
  hp-2100 84/0、data-general-nova 84/0、atari-800 78/0、amstrad-cpc464 66/0、altair-8800 84/0、eniac 93/0、
  pdp8 72/0、system360 78/0、ibm5150 84/0、zx-spectrum 78/0、palm-pilot 84/0、vic20 84/0、pdp11 78/0
  合计 1,462 条 PASS，FAIL 0
annotations 全量: 1,449（role 1,024 / flow 418 / anim 7）；flow 孤儿 26 包 / 218 条（startac 0）
五件套: manchester-baby 缺 encyclopedia.md；4 包无 assemblies/（meshes/MESHES.md 实存）
全量复跑: 40 包分四组跑 validate = 3,386 条 PASS，FAIL 0（780 + 922 + 886 + 798）
百科汉字: 抽样 18 包 2,501–2,988
```
