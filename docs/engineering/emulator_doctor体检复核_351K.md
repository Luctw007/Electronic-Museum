# emulator_doctor 体检复核 351K（docs/emulator_doctor体检复核_351K.md · TASK-351-K）

> TASK-351-K 交付。346-M v2 的滚动（v3）：复跑 emulator_doctor.py 三态体检，复核 8 槽位与部署就绪判定。

## ① 三态体检结果表（8 槽位 × 就位/缺失/降级）

| 槽位 | 状态 | 详情 |
|---|---|---|
| fake / fake-slot | 就位 | native 后端，无二进制要求 |
| mame-apple2 | 就位 | mame.exe（ver 探测超时 15s） |
| simh-pdp8 | 就位 | pdp8.exe（ver 已出 SIMH 横幅） |
| stella | 就位 | stella.exe（ver 无输出） |
| simh-hp2100 / simh-nova / simh-altair-8800 | 缺失 | 待用户装二进制 |

## ② 三台真跑二进制就位状态滚动

- MAME apple2 / SIMH pdp8 / Stella 2600 二进制均就位；simh-pdp8 ver 持续有 SIMH 横幅输出（用户侧已放置可运行二进制）。

## ③ 部署就绪判定行

```
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
RC=0
```

## ④ 变化登记

- 与 346-M 一致，无新槽位/状态变化；脚本尾部仍见 WMIC 黑名单拦截（环境侧，见 351-R）。

## ⑤ 滚动链说明

- 本卡为 341-J → 346-M → 351-K 的 v3 滚动：三态体检项、8 槽位、第三批四台预留态、部署就绪判定四要素沿用，仅复跑结果与变化注记随轮刷新。
