# TASK-387-P_完成报告（第三批四台 manifest 预审卡）

> 02 管线线 TASK-387-P 交付。完成日期：2026-12-10。正文字数（不含验收日志）：539。

## 一、任务与口径

本卡把第三批四台 manifest 预留方案从 v8 滚到 v9（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt），登记仍待用户点头。口径：预审不建正式 manifest、不改 01 线 slots、不下载模拟器二进制、不代用户点头；不跑 verify_all；无来源的 media_class 与许可标「需核实」。

## 二、执行动作

①继承 382-P v8 的八字段逐台预审表（目标设备 / device_class / backend_type / module=null reserved / binary_env / binary_hint / media_class / 许可）；②核四台模拟器在 34 条母表内均在册、实盘槽位仍 7 个；③登记枚举差提示与「统一用 computer」建议；④补 motorola-startac、osborne-1 两个转正模板与 388-C 参照；⑤写明唯一前置与下轮复测项。

## 三、结论与实测

387P 文档实测 3488 字节（382P 2879，+609）。四台字段齐备、仍全部预留方案态、未建 manifest，与 382-P 无回退；media_class 四台均 [需核实]、不适用 media:none 断言；openmsx-msx2 的历史值 console 仍待在 01 线建 manifest 时修正为 computer。基线 109/109 通过 rc=0 与本卡无冲突。

## 四、遗留/未做

四台均无二进制来源确认（binary_hint 只写目录名，实体由用户自备），转正后「真跑」仍依赖用户装置；唯一前置仍是用户点头（顺序确认 / 模拟器合规路径 / BIOS-ROM 红线三项），02 侧不预置、不代签。388-C 试产链跑通与第三批点头互不涉及，不互相推进。下轮复测点头是否到位、槽位是否由 7 增至 11、media_class 依据是否补齐。未跑全量门禁、未做 git、零联网零下载。

## 五、工程备注

- 预审表八字段照抄 v8 结构，只滚动「结论与参照」，避免逐轮重排导致字段漏项。
- module=null（reserved）与「不声称可玩、不下发二进制」绑定登记，防止预留态被误读为可玩。
- 把 387-N 的 minicomputer 枚举差作为转正提示，建议四台统一用 computer 申报。
- 388-C 的 ti99-4a 只作参照（validate 78/78），不写成第三批推进的证据。
- 未建 manifest、未改 01 线 slots、未下载任何模拟器二进制。

---

## 验收日志

```text
$ stat -c %s docs/第三批四台manifest预审_387P.md docs/第三批四台manifest预审_382P.md
3488   387P
2879   382P（母本未改）
$ grep -c 'null（reserved）' docs/第三批四台manifest预审_387P.md
4      （四台均预留方案态）
$ ls 01/repo/01/slots/emulators/ | wc -l
7      （未建正式 manifest，槽位数不变）
门禁基线（统筹实测、本轮唯一次）：109/109 通过 rc=0（2026-12-10，100 内容包 + 9 非包步）
阈值比对：四台八字段齐备；仍待用户点头，未下载二进制  ✔
```
