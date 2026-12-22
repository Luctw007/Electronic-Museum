# TASK-390-S_完成报告（键位速查卡 v11 卡）

> 05 游戏机线 TASK-390-S 交付。完成日期：2026-12-10。正文字数（不含验收日志）：530。

## 一、任务与口径

本卡把键位速查卡从 v10 滚到 v11，交付 research/console-batch2/游戏机键位速查卡_v11.md。口径：v10 母本只读不改（3,398 字节）；键位以各包 runtime.json 只读实测为准、不臆造；版本类另存新版。

## 二、执行动作

1. 读 v10 与其 8 台登记台，确认 390 轮新对象仍全为 planned、无 input_map。2. 列 8 台（Channel F、Intellivision、ColecoVision、Vectrex、Atari 5200、Sega Nomad、PC Engine GT、FDS）键位实测结论 0 新增。3. 写实体键清点与动作名预留表，两条口径提醒（模拟量不可压成十字键、Intellivision 数字键盘不可省）。4. 实扫目录与 content。5. 复测 v10 字节未动。

## 三、结论与实测

交付物实测 3,569 字节；v10 前后均 3,398 字节，零改动。8 台全部 planned、未产包、无 input_map，故 0 新增键位、不臆造；所有实体键形态标需核实，键名须符合 ^KEY_[A-Z0-9_]+$。目录 401/46、351/12/1、60 包；门禁 109/109、rc=0（统筹实测、本轮唯一次）。

## 四、遗留/未做

- 模拟摇杆/旋钮的 input_map 命名待产包后实测确定。
- Channel F / Intellivision 的非标准输入范式建议 emulator=none + 静态展签。
- 下一版 v12 预留；本卡不改任何 runtime / jsonl / 产包文件。

## 五、工程备注

键位卡最易错在「按机型通识编键名」：8 台都没产包、没有 runtime.json，任何 UP/DOWN/LEFT/RIGHT 断言都是臆造，本卡一律标需核实并只做动作名预留。第二处坑是把 Vectrex / Atari 5200 / Channel F 的模拟量输入压成十字键模板，产包时会「能进不能玩」，故单列口径提醒。

本卡纯文档，不产包、不 allocate、不改 jsonl、零 git。

史实无来源处一律标「需核实」，不作断言或精确数值声明。

门禁只引用统筹实测值，本线按禁令未运行 verify_all。

id 按目录 id 精确匹配并留行号，不按名称推测取号。

只改 //LUCTW/work/05/，未动 01/02/03/04 线任何文件。

内置固化 ROM 只标注不随附，介质档由用户在 slots/ 自备。

---

## 验收日志

```text
$ stat -c%s docs/research/console-batch2/游戏机键位速查卡_v11.md
  3,569 字节
$ stat -c%s docs/research/console-batch2/游戏机键位速查卡_v10.md
  3,398（母本，前后未动）
$ 键位实测
  8 台全 planned、无 input_map，0 新增键位
$ 下载/改动核查
  0 下载；未改任何 jsonl / runtime / 产包文件
$ python 实扫 docs/catalog/游戏机与手持大类_目录_v2.jsonl
  非空记录 401，status: planned 355 / done 46，重复 id 0
$ python 实扫 docs/catalog/家电影音与外设大类_目录_v2.jsonl
  非空记录 351，status: planned 338 / done 12 / researching 1
$ ls content/ | wc -l
  60（包目录）
门禁（统筹实测、本轮唯一次）：109/109 通过，rc=0（本线未运行 verify_all）
阈值比对：无硬门槛（自设 ≥3,000），3,569 ✅
```
