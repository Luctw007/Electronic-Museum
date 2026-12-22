# emulator_doctor 体检复核 346M（docs/emulator_doctor体检复核_346M.md · TASK-346-M）

> TASK-346-M 交付。341-J 的滚动复核（v2）：实跑 emulator_doctor.py 三态体检，复核三台真跑二进制与网关自检。

## ① 体检输出登记表

| 体检项 | 状态 | 详情 |
|---|---|---|
| mame_binary | OK | third_party\mame\mame.exe（ver 探测超时 15s） |
| simh_binary | OK | third_party\simh\pdp8.exe（ver 已出 SIMH 横幅，较 341 超时→有输出） |
| stella_binary | OK | third_party\stella\stella.exe（无输出） |
| gateway_self_test | OK | 网关可正常起停（端口 17338） |
| rom_location_hint | HINT | 仅提示位置、不自动下载 |
| slot:fake / fake-slot | OK | native 后端 |
| slot:mame-apple2 | OK | mame.exe（ver 探测超时） |
| slot:simh-pdp8 | OK | pdp8.exe（ver 有 SIMH 输出） |
| slot:stella | OK | stella.exe（无输出） |
| slot:simh-hp2100 / nova / altair-8800 | MISSING | 待用户装二进制 |
| slot_media_dirs | HINT | 介质目录 0 个 |

## ② 8 槽位登记

fake、fake-slot、mame-apple2、simh-pdp8、stella、simh-hp2100、simh-nova、simh-altair-8800——三台真跑二进制就位、第二批三槽 MISSING。

## ③ 第三批四台预留态登记

hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt：未建 manifest、不入 doctor slot 列表，「待用户点头后登记」。

## ④ 部署就绪判定行转录

```
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
RC=0
```

## ⑤ 与 341-J 变化注记

- simh-pdp8 的 ver 探测由「超时」变为「有 SIMH 横幅输出」（用户侧已放置可运行 pdp8 二进制），不影响「三台真跑二进制 齐」结论。
