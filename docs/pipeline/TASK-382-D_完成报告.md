# TASK-382-D_完成报告（许可台账滚动核查卡 v16）

> 02 管线线 TASK-382-D 交付。完成日期：2026-12-10。正文字数（不含验收日志）：519。

## 一、任务与口径

滚动 377-D 的许可台账 v15 至 v16，登记本轮新增包 osborne-1 的许可结构，复核待核实项与台账漂移。口径：不产包、不下载许可证文本或系统盘、不改 03 线 THIRD_PARTY 原文；无来源条款一律标「需核实」。

## 二、执行动作

1. 读 `03/repo/content/osborne-1/THIRD_PARTY.md`，逐行登记四类资产（Wikipedia 三条 cc 文档索引 + CHM 视觉参考）与模拟器行；
2. 核 runtime：`emulator=none`、`media_hint=floppy`、`bios_required=false`、`bios_guide_url=null`，R-092 口径成立；
3. 复核候选模拟器许可清单，新增 Z80/CP/M 通用模拟器覆盖度一项待核实；
4. 复跑 catalog_ref 确认 99 包 / 1583 行、REF 全 0。

## 三、结论与实测

台账 v16 为 2907 字节；osborne-1 的许可结构为「原创占位盒 + cc 文档索引 + 模拟器需核实 + 零 ROM」，无第三方再分发资产；待核实项由 3 组扩为 4 组，未把任何「需核实」写成「已核实」。

## 四、遗留/未做

Osborne 1 的 Z80/CP/M 模拟器覆盖度与许可仍待核实，`emulator=none` 下不声称可玩；hp-2100 的 SIMH 版本条款原文仍未取得；850 固件红线不变。

## 五、工程备注

- 新增包许可行随包落盘，R-091 三件套断言 PASS，故本轮无新增许可行缺口。
- THIRD_PARTY 只读不写，台账只登记结论，两者分工与 352 轮以来一致。
- 本轮把「模拟器行」单独抽出登记，原因是 emulator=none 的包最容易在许可侧被误认为无事可记，实际仍需写清「为何不装」。
- 待核实项采用分组登记而非逐条罗列，条目数从 40 余行压到 4 组，可读性优先。
- 台账未引入任何新许可分档名称，沿用 cc / visual_reference_only / 需核实三档。
- 若后续 osborne-1 转真跑，须先补模拟器许可原文与覆盖度证据，本卡已把该前置写在待核实项内。
- 本轮未新增下载行为，许可证文本仍以仓库内 licenses 目录既有文件为准。

---

## 验收日志

```text
$ stat -c %s docs/许可台账滚动核查卡_v16.md
2907 docs/许可台账滚动核查卡_v16.md
$ grep -c "osborne-1" docs/许可台账滚动核查卡_v16.md
4      （标题段 / 表格 / 结论 / 待核实项）
$ grep -c "需核实" docs/许可台账滚动核查卡_v16.md
5
$ python tools/validate/catalog_ref_check.py | tail -1
FAIL 0
```
