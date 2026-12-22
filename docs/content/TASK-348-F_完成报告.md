# TASK-348-F_完成报告

> 卡号：348-F（03 内容线）；主题：第四批 9 台产包字段清单；完成日期：2026-12-06。

## 一、交付物清单

1. `D:\work\03\repo\docs\research\第四批9台产包字段清单_348F.md`，实测 14,114 字节，满足 ≥3000 字节要求，共 76 行，其中表格数据行 51 行。
2. 九台逐台字段清单表：Amstrad CPC 464、Atari 800、Nokia 5110、Motorola StarTAC、Manchester Mark 1、IBM 701、Osborne 1、TI-99/4A、Palm III，每行含目录 id、device_id 建议、name、era、manufacturer、接口、模拟器候选、素材齐备度、需核实清单。
3. 接口「需核实」专项清单逐台列出主机与外设待补项、补齐所需证据与影响面；厂商名差异登记覆盖 Osborne 1 与 TI-99/4A，另补登 Manchester Mark 1 的中英文差异；边界声明写明只出清单、不产包、不改 jsonl。

## 二、验收命令与退出码

```
（两个目录实扫，9 台均为 planned / device_id=null）
C-PC-000059 / C-PC-000027 / M-MP-000016 / M-MP-000027 / C-EC-000011
C-MF-000001 / C-PC-000115 / C-PC-000063 / M-PD-000005

py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
结果：102/102 通过
VERIFY_RC=0

py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate
[catalog] 摄取 5 文件 1583 行，错误 0
INGEST_RC=0
```

本卡纯文档，`validate.py` 不适用。

## 三、验收自证

交付物 14,114 字节；九行产包字段清单表齐全；接口需核实专项与厂商名差异登记均命中；九台目录实扫与 343-C 逐字段一致，零新增不一致。另登记两处 device_id 书写差异：Manchester Mark 1 有 `manchester-mark1` 与 `manchester-mark-1` 两种写法，TI-99/4A 有 `ti-99-4a` 与 `ti-994a` 两种写法，建议产包前按 02 线口径统一。

## 四、与任务书的漂移

- 任务书只要求登记 Osborne 1 与 TI-99/4A 的厂商名差异，实际扫描又发现 Manchester Mark 1 的中英文表述差异，已如实补登，未扩大为定案。
- 未产包、未 allocate、未改 jsonl，与「只出字段清单」边界一致。

## 五、遗留/未做

- 九台仍为 planned、device_id=null，真号回填留待产包过闸后由后续卡执行。
- 接口细节与模拟器许可均标「需核实」，须在产包前补齐证据，去向已写入专项清单。
- 九台素材齐备度按五件定义逐项核对，文本类基本齐备，几何与贴图类普遍缺失；产包时须先按 348-O 的转产流程补齐网格与贴图，再回填真号。字段清单把需核实项与阻塞面分开列示，便于先补证据、后建模，减少返工。清单可直接供产包线逐台取用。
- git 收口由统筹负责，本线未做任何 git 操作。
