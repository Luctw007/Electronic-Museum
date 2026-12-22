# release_check R5 硬断言复核 351E（docs/release_check_R5硬断言复核_351E.md · TASK-351-E）

> TASK-351-E 交付。346-G 的滚动复核：实跑 release_check.py 复核 R5 各断言，产出「硬断言 FAIL 0 + 非用户阻塞项登记」存证卡。

## ① release_check 输出尾部转录

```
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康汇总：live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5 / missing 0（无）
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt（预留方案态，321-A 维持暂停）
[INFO] R6 完工包 ready 94 / wip 0（恒信息级，不计 rc）
汇总：硬断言 FAIL 0 处 → rc=0
RC=0
```

## ② R5 各断言状态表

| 断言 | 状态 |
|---|---|
| R5-a 销账 6/6 / R5-b 排期 10/10 / R5-c 待实机 69==69 / R5-d 文档 9/9 / R5-e 残留 0 | [INFO] 信息级，R5_HARD=False 不计 rc |
| R5-f 扩展自守（判硬） | [PASS] FAIL 0 处 |
| R5_HARD | 维持 False（不转硬） |

## ③ 硬断言清单登记

- R1 验收基线（103/103）、R2 三台真跑 live + 三份许可、R3 完工包 94≥30、R5-f 自守、--smoke——硬断言 **FAIL 0 处**。

## ④ 非用户阻塞项登记段

- 非阻塞项：R1/R2/R3/R5-f/--smoke 清零或信息级放行；R4/R6/R5-a~e 信息级。
- 用户侧条目（B-4/F-13/F-14/69 项）只登记现状不判通过，不销账、不转硬、不代填实测值。
