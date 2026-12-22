# emulator_doctor 体检复核 356J（docs/emulator_doctor体检复核_356J.md · TASK-356-J）

> TASK-356-J 交付。351-K 的滚动：复核 emulator_doctor 三态体检，登记各模拟器槽位健康度。

## ① 8 槽位三态健康度

| 槽位 | 状态 | 说明 |
|---|---|---|
| fake / fake-slot | 就位 | native 后端 |
| mame-apple2 | 就位 | mame.exe（ver 探测超时） |
| simh-pdp8 | 就位 | pdp8.exe（ver 有 SIMH 横幅） |
| stella | 就位 | stella.exe（ver 无输出） |
| simh-hp2100 / simh-nova / simh-altair-8800 | 缺失 | 待用户装二进制 |

## ② 部署就绪判定

```
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
RC=0
```

## ③ 变化登记

- 356-B 注册后 simh-altair-8800 仍 MISSING（二进制未装），属预期；其余与 351-K 一致。
