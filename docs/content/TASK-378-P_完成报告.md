# TASK-378-P_完成报告（真跑联动文案 v8）

> 03 内容线 TASK-378-P 交付。完成日期：2026-12-09。正文字数（不含验收日志）：506。

## 一、任务与口径

本卡承 373P，把「内容包声明的模拟器」与「网关实际注册的模拟器」对齐，输出 `docs/research/真跑联动文案v8_378P.md`（12,627 字节）。口径是只读实扫：不猜别名、不代注册，凡是网关认不出的键，一律在文案里标「待注册」。

## 二、执行动作

1. 实扫 `01/gw/gateway.py`：`EMULATORS` 7 条（fake、simh-pdp8、stella、mame-apple2、simh-altair-8800、simh-nova、simh-hp2100），`CANONICAL_ALIASES` 5 条，`slots/emulators/` 7 个。
2. 逐键跑 `canonical()`：altair8800 → simh-altair-8800 可解析；simh-hp2100 已由 376-B 注册，可解析。
3. 统计 39 包 `runtime.emulator`：none 28 / 非 none 11，逐包列出映射结果。
4. 登记 7 个不可解析键：uae、caprice32、beebem、vice、qedsac、pc86box、davidpsharp-baby。

## 三、结论与实测

7 条 EMULATORS 与 7 个槽位一一对应，无「注册了但无槽位」或「有槽位但未注册」。非 none 的 11 包中，可解析者落在 simh-pdp8 / stella / mame-apple2 / simh-altair-8800 / simh-nova / simh-hp2100 六类；7 个键不可解析，覆盖 7 包，文案统一标「待 01 线注册」。none 的 28 包不含任何模拟器依赖。

## 四、遗留/未做

- 7 个不可解析键需 01 线统一注册，03 线不自行猜别名或改包里的 emulator 值。
- 文案只做映射表，不承诺「注册后即可跑通」：真跑通还需槽位脚本与 ROM 就位，后者受红线约束不下载。
- 未对模拟器版本做核对，只对键名做对齐。
- 联动文案只覆盖「键能否解析」，不覆盖「解析后能否起机」：起机还依赖槽位脚本与介质，后者受红线约束不入库。

## 五、工程备注

初稿在 none 一行举例时写「osborne-1 / vax11 为非 none」，与实测正好相反：这两包都是 none。错误来自「新产包应该更完整」的直觉，而不是扫描结果。修正为「其余全部（含本轮新产 osborne-1 与转产 vax11）」后与数据一致。教训是联动文案里任何「举例」都必须来自扫描输出，不能来自对包质量的推断。

---

## 验收日志

```text
$ python .scan_gateway.py D:/work/01/repo/01/gw/gateway.py
  EMULATORS 7 / CANONICAL_ALIASES 5 / slots/emulators 7
  canonical(altair8800) -> simh-altair-8800
  canonical(simh-hp2100) -> simh-hp2100（376-B 已注册）
  不可解析 7 键：uae caprice32 beebem vice qedsac pc86box davidpsharp-baby
$ python .scan_runtime.py content/
  runtime.emulator：none 28 / 非 none 11
真跑联动文案v8_378P.md = 12,627 字节
```
