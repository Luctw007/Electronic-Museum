# release_check R5 硬断言复核 356D（docs/release_check_R5硬断言复核_356D.md · TASK-356-D）

> TASK-356-D 交付。351-E 的滚动：复核 release_check.py 硬断言 FAIL 0，登记 R5 四前提仍待用户。

## ① release_check 输出尾部

```
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康汇总：live 3 / dry-run 5 / missing 0
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt（预留方案态，321-A 维持暂停）
[INFO] R6 完工包 ready 94 / wip 0
汇总：硬断言 FAIL 0 处 → rc=0
```

## ② R5 四前提口径

- B-4 实测 / F-13 二进制 / F-14 六项实机 / 69 项走查——均未齐、均待用户；R5-a~e 恒信息级、R5-f 判硬自守 PASS、R5_HARD 维持 False。

## ③ 结论

- 硬断言 FAIL 0 处 rc=0；不销账、不转硬、不代填实测值。
