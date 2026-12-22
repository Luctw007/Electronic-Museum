# TASK-390-Q_完成报告（THIRD_PARTY 红线逐包复核卡）

> 05 游戏机线 TASK-390-Q 交付。完成日期：2026-12-10。正文字数（不含验收日志）：535。

## 一、任务与口径

本卡逐包复核 THIRD_PARTY 红线并滚到 v10，交付 docs 根区 390Q_THIRD_PARTY复核.md。口径：只读复核、不改包、不改 jsonl；v9 母本（3,448 字节）不改；复做包名 ↔ 目录 id 双向核对。

## 二、执行动作

1. 枚举 content/ 60 个包目录，逐个判定 THIRD_PARTY.md / encyclopedia.md / annotations/annotations.json 三件套。2. 按 device_id 反查两份 jsonl，核对 id/name/status 与重复。3. 复做双向核对（58 命中 / 2 转正待回填 / 0 重复 / 0 status 错位）。4. 抽查 390 轮 8 个新对象与 390-D 补平台模型的红线口径命中。5. 复测 v9 字节未动。

## 三、结论与实测

交付物实测 3,509 字节；v9 前后均 3,448 字节，零改动。60/60 三件套齐备、0 缺件；58/60 包名与目录 id 一一对应，2/60 为 apple-ii / apple-iie 转正待回填（非缺件、非错位）；ID_DUP=0、STATUS_MISMATCH=0。目录 401/46、351/12/1、60 包；门禁 109/109、rc=0（统筹实测、本轮唯一次）。

## 四、遗留/未做

- GrabCAD 整机级模型（NES）许可不在白名单，挂需核实、待统筹决定。
- 转正 2 包 id 仍待 01 线回填。
- 下一版 v11 预留；本卡不改任何包文件、0 下载。

## 五、工程备注

最易错是把 2 个未命中包判成缺件：apple-ii / apple-iie 是既定「转正待回填」，与 P 台账、apple-ii v14 §三、总索引 v18 §二 三处一致，误判会让 60 包基线崩掉。第二处坑是 390-D 的 CC BY 模型——模型≠ROM，其合规走许可与署名回写 THIRD_PARTY，不能按 FR-E3 写成 ROM 自备，也不能因「开源」就默认可随附。

本卡全部数字均来自 2026-12-10 本线实扫，未沿用上轮结论。

版本类文件一律另存新档，旧版原文与字节数前后逐一复测不变。

红线自查：不下载 ROM/BIOS/二进制/贴图，只做清单级引用。

本卡纯文档，不产包、不 allocate、不改 jsonl、零 git。

史实无来源处一律标「需核实」，不作断言或精确数值声明。

门禁只引用统筹实测值，本线按禁令未运行 verify_all。

---

## 验收日志

```text
$ stat -c%s docs/390Q_THIRD_PARTY复核.md
  3,509 字节
$ stat -c%s docs/385Q_THIRD_PARTY复核.md
  3,448（母本，前后未动）
$ 逐包三件套
  TOTAL_PACKAGES=60 / ALL_THREE_OK_COUNT=60 / 0 缺件
$ 双向核对
  ID_MATCH=58 / ID_UNMATCHED=2 / ID_DUP=0 / STATUS_MISMATCH=0
$ python 实扫 docs/catalog/游戏机与手持大类_目录_v2.jsonl
  非空记录 401，status: planned 355 / done 46，重复 id 0
$ python 实扫 docs/catalog/家电影音与外设大类_目录_v2.jsonl
  非空记录 351，status: planned 338 / done 12 / researching 1
$ ls content/ | wc -l
  60（包目录）
门禁（统筹实测、本轮唯一次）：109/109 通过，rc=0（本线未运行 verify_all）
阈值比对：无硬门槛（自设 ≥3,000），3,509 ✅
```
