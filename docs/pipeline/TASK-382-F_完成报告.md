# TASK-382-F_完成报告（firmware_refs 字段收尾复核卡）

> 02 管线线 TASK-382-F 交付。完成日期：2026-12-10。正文字数（不含验收日志）：507。

## 一、任务与口径

复核 `firmware_refs` 字段收尾状态（347-H 采纳落地 + 352-F 收尾），确认包数由 98 增至 99 后字段仍零使用、R-092 断言仍保持。口径：只读复核，不改包、不改 schema、不改 01 线断言。

## 二、执行动作

1. 对 03 的 39 包与 05 的 60 包共 99 个 `meta.json` 逐个读入、字符串检索 `firmware_refs`；
2. 读 schema 确认字段定义存在且非必填，把「零使用」与「定义缺失」分开登记；
3. 交叉核对 regress 101 包与 catalog_ref 99 包，确认零使用不触发断言；
4. 单独核对新增包 osborne-1 的 runtime 口径，登记为「不使用」正向样例。

## 三、结论与实测

复核文档 2215 字节。99 包命中 **0**，schema 仍 15701 字节，regress PASS 101 / FAIL 0，catalog_ref FAIL 0，三项（已采纳已落地、零使用、零回归）成立；规范台账 v9 §三 状态维持不变。

## 四、遗留/未做

补登待办中「精确关联任务号」一项仍待补（历史遗留，不影响结论）；0.3 schema 新字段同样无包使用，与 382-J 同一遗留。

## 五、工程备注

- 零使用不等于字段无用：对 emulator=none 的包，firmware_refs 的「不填」本身就是合规表达。
- 检索用字符串匹配而非 JSON 键遍历，可捕获注释与残留键，误报率低。
- 本轮把 osborne-1 作为正向样例登记，是因为它同时满足「无模拟器、不随附系统盘、参数标需核实」三个条件。
- schema 字节数与 md5 均与 377 轮一致，说明本轮无人动过 schema，字段状态变化只可能来自包侧。
- 若下一轮出现首个填写 firmware_refs 的包，验收需同时核 url 为 http/https 且不指向二进制下载页。
- 复核未涉及 01 线的断言代码，R-092 的执行体仍以 verify_all 为准。
- 该字段自 347-H 采纳以来已连续多轮零使用，属于「可选但暂无需求」的常态，不必为使用率做补救。

---

## 验收日志

```text
$ stat -c %s docs/firmware_refs收尾复核_382F.md
2215 docs/firmware_refs收尾复核_382F.md
$ python -  （逐包检索 meta.json 的 firmware_refs）
pkgs with firmware_refs: 0 []   （99 包扫描）
$ stat -c %s content/schema/device_spec.schema.json
15701
$ python tools/regress/regress_all.py | tail -1
汇总：101 包，PASS 101，FAIL 0
```
