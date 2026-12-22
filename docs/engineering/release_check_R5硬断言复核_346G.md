# release_check R5 硬断言复核 346G（docs/release_check_R5硬断言复核_346G.md · TASK-346-G）

> TASK-346-G 交付。实跑 release_check.py 复核 R5 各断言状态，产出「硬断言 FAIL 0 + 非用户阻塞项登记」存证卡。

## ① release_check 输出尾部转录

```
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康汇总：live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5（...）/ missing 0（无）
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt（预留方案态，321-A 维持暂停）
[INFO] R6 完工包 ready 93 / wip 0（恒信息级，不计 rc）
汇总：硬断言 FAIL 0 处 → rc=0
RC=0
```

## ② R5 各断言状态表

| 断言 | 状态 |
|---|---|
| R5-a 销账登记（§① F-1~F-6 6/6） | [INFO] 信息级，R5_HARD=False 不计 rc |
| R5-b 排期登记（§② F-7~F-16 10/10） | [INFO] 信息级，不计 rc |
| R5-c 待实机条数一致（69==69） | [INFO] 信息级，不计 rc |
| R5-d 封版文档齐备（9/9） | [INFO] 信息级，不计 rc |
| R5-e 「已通过」残留扫描（命中 0） | [INFO] 恒信息级，不计 rc |
| R5-f 扩展自守（判硬） | [PASS] FAIL 0 处 |
| R5_HARD | 维持 False（不转硬） |

## ③ 硬断言清单登记

- R1 验收基线 102/102 PASS、R2 三台真跑 live + 三份许可 PASS、R3 完工包 93≥30 PASS、R5-f 自守 PASS、--smoke PASS——硬断言 **FAIL 0 处**。

## ④ 非用户阻塞项登记段

- 非阻塞项：R1/R2/R3/R5-f/--smoke 清零或信息级放行；R4/R6/R5-a~e 信息级。
- 用户侧条目（B-4 实测 / F-13 二进制 / F-14 六项实机 / 69 项走查）只登记现状不判通过，不销账、不转硬、不代填实测值。
