# emulator_doctor 体检复核 386J（docs/emulator_doctor体检复核_386J.md · TASK-386-J）

> TASK-386-J 交付。381-J 的滚动：复核 emulator_doctor 三态体检结果（含 nova / hp2100 / altair）。

## ① 本轮实测（尾部三态）

```
[OK] mame_binary        ...\third_party\mame\mame.exe ver=0.289 (mame0289)
[OK] simh_binary        ...\third_party\simh\pdp8.exe ver=CPU:PC  ORDATAD(...)
[OK] stella_binary      ...\third_party\stella\stella.exe ver=（无输出）
[OK] gateway_self_test  网关可正常起停（端口 17338）
[HINT] rom_location_hint ROM 红线：仅提示位置、不自动下载（apple2/simh/a2600）
[OK] slot:fake / slot:fake-slot（native 无二进制要求）
[OK] slot:mame-apple2   ...mame.exe ver=0.289 (mame0289)
[MISSING] slot:simh-altair-8800 third_party\simh\altair8800
[MISSING] slot:simh-hp2100   third_party/simh/hp2100
[MISSING] slot:simh-nova     third_party\simh\nova
[OK] slot:simh-pdp8 / slot:stella
[HINT] slot_media_dirs 介质目录 0 个
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
rc=0
```

## ② 与 381-J 的变化

| 项 | 381-J | 386-J | 说明 |
|---|---|---|---|
| 体检项总数 | 14 | 14 | 持平 |
| 阻断项 | 3（全为待装二进制） | 3（同） | 持平 |
| mame 版本 | `0.289 (mame0289)` | `0.289 (mame0289)` | 381-S 阈值 45s 持续生效，无超时 |
| 槽位 | 8 | 8 | 持平 |
| 末尾 WMIC 提示 | 有 | 仍有 | 环境侧，未闭环（386-Q） |

- 本轮单次跑完，mame 两次探测均返回版本号，未出现 `timed out`；说明 45s 阈值对 316 MB 二进制的约 30s 启动等待是够用的。
- 阻断 3 项全部是"用户未装二进制"，非代码问题，不新增缺陷档案（与 386-C 一致）。

## ③ 三态统计

- OK 9 项（mame / simh / stella / gateway_self_test / slot:fake / slot:fake-slot / slot:mame-apple2 / slot:simh-pdp8 / slot:stella）。
- MISSING 3 项（altair8800 / hp2100 / nova，全为待装二进制，见 386-H）。
- HINT 2 项（rom_location_hint、slot_media_dirs 0 个）。
- 三态之外无 FAIL，故 rc=0；"阻断 3 项"与"rc=0"并存属既有口径：doctor 对 MISSING 只统计不置 rc，硬门禁在 release_check 的 R2/R6。

## ④ 结论

体检可完整跑完并给出可读三态：阻断 3 项全部是"用户未装二进制"；mame 版本探测稳定可读；部署就绪判定仍为"三台真跑二进制齐 · 介质目录 0"，与就绪口径一致。

## ⑤ 遗留

- WMIC 黑名单提示仍在（见 386-Q），它不改变三态计数，但会让真跑握手证据链断在环境侧，需统筹放开策略后复测 mame 约 30s 等待的成因是否唯一。
