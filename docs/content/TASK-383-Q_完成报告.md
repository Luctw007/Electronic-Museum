# TASK-383-Q_完成报告（真跑联动文案卡）

> 03 内容线 TASK-383-Q 交付。完成日期：2026-12-10。正文字数（不含验收日志）：555。

## 一、任务与口径

续真跑联动文案，含 hp-2100 注册后的联动口径。只读 01 线网关注册表 `EMULATORS`、别名表 `CANONICAL_ALIASES`、槽位目录 `slots/emulators/`，并统计 40 包 `runtime.emulator` 分布；只出文案与登记，不改运行时、不改包、不下载二进制。

## 二、执行动作

实扫注册表 7 键与别名 5 条、槽位 7 个；统计 40 包 emulator 分布（none 29 / 非 none 11）；用 `slot_loader.canonical()` 实测 11 个包内值的归一结果；写 hp-2100 展签与帮助页文案、StarTAC（none 口径）展签文案、7 个未注册 key 的「可写/不可写」对照表；输出 `真跑联动文案v9_383Q.md`（7,575 B）。

## 三、结论与实测

真跑侧零结构变化：EMULATORS 7、别名 5、槽位 7、不可解析 key 7 全部与 v8 一致；唯一新增包走 none，不引入新槽位需求。归一实测：simh-altair8800 → simh-altair-8800 命中，simh-pdp8 / simh-nova / simh-hp2100 命中，uae 等 7 键原样返回（未注册）。cray-1 转产后 emulator 仍为 none，文案不得因「有真实网格」暗示可运行。

## 四、遗留/未做

7 个 key 待 01 线注册，03 线不猜别名、不造 key；`mame-apple2` 处于「有槽无包」（apple-ii 缺包）；key 命名不一致（simh-pdp8 带连字符、simh-altair8800 靠别名）沿用 v8 登记；未做真跑联调，文案为静态口径。

## 五、工程备注

注册表与槽位只读引用，未改 01 线任何文件；许可文字照录并保留「需核实」。StarTAC 的 `flip_open` 动作只驱动装配动画，不触发网络行为，文案已在边界中写明。

文案统一采用「需用户自备二进制」的表述，是为了同时满足许可合规与用户预期：既不暗示本馆随附模拟器，也不把「可运行」说死。7 个未注册 key 一律写「槽位预留」，待 01 线注册后由 03 线改写，避免文案先于注册跑在前面。

文案里所有「可运行」表述都被替换为「需用户自备二进制后接入」，这是本轮口径上最实质的一处收紧；它同时解决了许可合规与展签预期两个问题，也避免了下游把演示向包误当成品。
---

## 验收日志

```text
stat: docs/research/真跑联动文案v9_383Q.md = 7,575 B
注册表: EMULATORS 7（fake/simh-pdp8/stella/mame-apple2/simh-altair-8800/simh-nova/simh-hp2100）
别名: CANONICAL_ALIASES 5；槽位: slots/emulators 7
包分布: none 29 / 非 none 11（simh-pdp8、simh-altair8800、simh-nova、simh-hp2100 各 1 + 7 未注册 key 各 1）
归实测: simh-altair8800→simh-altair-8800；uae/caprice32/beebem/vice/qedsac/pc86box/davidpsharp-baby 原样返回
```
