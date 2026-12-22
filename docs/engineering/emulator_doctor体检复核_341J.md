# emulator_doctor 体检复核 341J（docs/emulator_doctor体检复核_341J.md · TASK-341-J）

> TASK-341-J 交付。实跑 emulator_doctor.py 三态体检（OK/MISSING/HINT），复核三台真跑二进制与网关自检状态，
> 登记 8 槽位与第三批四台预留态。只改 01 目录，纯体检复核存证。

## ① 体检输出登记表

| 体检项 | 状态 | 详情 | 处置 |
|---|---|---|---|
| mame_binary | OK | third_party\mame\mame.exe（ver 探测超时 15s） | 就位 |
| simh_binary | OK | third_party\simh\pdp8.exe（ver 探测超时 15s） | 就位 |
| stella_binary | OK | third_party\stella\stella.exe（无输出） | 就位 |
| gateway_self_test | OK | 网关可正常起停（端口 17338） | 健康 |
| rom_location_hint | HINT | 仅提示位置、不自动下载（apple2/simh/a2600 用户自备） | 红线提示 |
| slot:fake | OK | native 后端，无二进制要求 | — |
| slot:fake-slot | OK | native 后端，无二进制要求 | — |
| slot:mame-apple2 | OK | mame.exe（ver 探测超时） | 就位 |
| slot:simh-pdp8 | OK | pdp8.exe（ver 探测超时） | 就位 |
| slot:stella | OK | stella.exe（无输出） | 就位 |
| slot:simh-hp2100 | MISSING | third_party/simh/hp2100 | 待用户装二进制 |
| slot:simh-nova | MISSING | third_party/simh/nova | 待用户装二进制 |
| slot:simh-altair-8800 | MISSING | third_party/simh/altair8800 | 待用户装二进制 |
| slot_media_dirs | HINT | 介质目录 0 个 | 用户自备 |

## ② 8 槽位登记（以 doctor slot:* 行实际输出为准）

fake、fake-slot、mame-apple2、simh-pdp8、stella、simh-hp2100、simh-nova、simh-altair-8800 —— 共 8 槽位；其中三台真跑（mame-apple2/simh-pdp8/stella）二进制就位，第二批三槽（hp2100/nova/altair-8800）MISSING。

## ③ 第三批四台预留态登记

hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt：**未建 manifest、不入 doctor slot 列表**，注明「待用户点头后登记」。

## ④ 部署就绪判定行转录

```
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
RC=0
```

## ⑤ 输出尾部

- 见 §④；三台真跑二进制「齐」，第二批三槽 MISSING 不阻断三台真跑判定，介质目录 0（用户自备）。
