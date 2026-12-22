# TASK-381-I_完成报告（第三批四台预留方案态复核卡）

> 01 工程线 TASK-381-I 交付。完成日期：2026-12-10。正文字数（不含验收日志）：507。

## 一、任务与口径

复核第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）的预留方案态，交付 `docs/第三批四台预留方案态复核_381I.md`，结论落"仍待用户点头"。口径：只读槽位与 release_check 输出，不建 manifest、不改白名单；四台许可条款一律标 [需核实]，不凭印象写。

## 二、执行动作

1. 取母本：任务卡写 `第三批四台预留方案态复核_376I.md`，实际为 `docs/第三批四台预留方案态复核_376J.md`（1652 字节），按实际文件取用并回写偏差。
2. 跑 `slot_consistency_check.py`，抓四条"第三批槽位 … 未建 manifest" INFO。
3. 跑 `release_check.py`，抓 R6"第三批四台未建槽位"一行，确认四台不在 live/dry-run 统计内。
4. 复核解冻三条件（用户点头 / 许可补齐 / 二进制就位）与"刻意不建 manifest"的理由。
5. 与 376-J 逐项对照状态、口径、条件。

## 三、结论与实测

四台维持预留方案态，manifest 全未建，与 376-J、371-J 零差异；`release_check` R6 仍把四台单独列为未建槽位，未污染 live 3 / dry-run 5 / missing 0 的读数，也未进入 doctor 的 14 项体检，故体检阻断数不受影响。许可条款（Hercules / openMSX / Mini vMac / 86Box）标 [需核实]，待逐项目取官方 LICENSE。文档 2370 字节。本轮零代码改动。

## 四、遗留/未做

① 四台仍待用户点头；② 四份许可记录未补（需核实官方条款，不做推测；许可不明不得进仓，与 MAME/Stella 同等准入条件）；③ 未做四台的可行性预研（后端接口、输入映射、画面格式）；④ 未建任何 manifest 或槽位目录；⑤ 未评估四台对 8 槽上限的影响；⑥ 未做四台的许可风险分级（GPL / 非商用混淆风险待核）。

## 五、工程备注

"不建半成品槽位"是 321-A 订的口径，本轮继续遵守：宁可缺，不可让 doctor 报 missing 拉低口径。四台的 id 已固定，后续建槽不需改名。

---

## 验收日志

```text
$ stat -c%s docs/第三批四台预留方案态复核_381I.md
2370

$ python scripts/slot_consistency_check.py | grep 第三批
[INFO] 第三批槽位 hercules-s370：未建 manifest（预留方案态，321-A 维持暂停）
[INFO] 第三批槽位 openmsx-msx2：未建 manifest（预留方案态，321-A 维持暂停）
[INFO] 第三批槽位 mini-vmac-macplus：未建 manifest（预留方案态，321-A 维持暂停）
[INFO] 第三批槽位 86box-pcxt：未建 manifest（预留方案态，321-A 维持暂停）

$ python scripts/release_check.py | grep -c "第三批四台未建槽位"
1

$ ls slots/ | grep -E "hercules|openmsx|vmac|86box"
（无输出：四台槽位目录均未创建）

# 阈值比对：预留 4/4 维持（期望 4，漂移 0）；manifest 新建 0（期望 0）
```
