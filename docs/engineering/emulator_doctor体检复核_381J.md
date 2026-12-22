# emulator_doctor 体检复核 381J（docs/emulator_doctor体检复核_381J.md · TASK-381-J）

> TASK-381-J 交付。376-K 的滚动：复核 emulator_doctor 三态体检结果（含 nova / hp2100 / altair）。

## ① 本轮实测（尾部三态）

```
[OK] mame_binary        ...\third_party\mame\mame.exe ver=0.289 (mame0289)
[OK] simh_binary        ...\third_party\simh\pdp8.exe ver=CPU:PC  ORDATAD(...)      # SIMH 横幅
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
```

- 全程耗时 93s（其中 mame 探测两次各约 31s，占大头）。

## ② 与 376-K 的变化

| 项 | 376-K | 381-J | 说明 |
|---|---|---|---|
| 体检项总数 | 14 | 14 | 持平 |
| 阻断项 | 3（全为待装二进制） | 3（同） | 持平 |
| mame 版本 | `（探测失败: timed out after 15 seconds）` | **`0.289 (mame0289)`** | 381-S 把 mame 探测阈值 15s→45s 后恢复可读 |
| 槽位 | 8 | 8 | 持平 |
| 末尾 WMIC 提示 | 有 | 仍有 | 环境侧，未闭环（381-Q） |

- 关键判断：mame 探测此前判失败并非二进制损坏，而是 mame.exe（316 MB）启动阶段存在约 30s 固定等待，超过 15s 阈值；375/376 两轮把它当"探测失败"降级处理，掩盖了真实版本号。

## ③ 三态统计

- OK 9 项（mame / simh / stella / gateway_self_test / slot:fake / slot:fake-slot / slot:mame-apple2 / slot:simh-pdp8 / slot:stella）。
- MISSING 3 项（altair8800 / hp2100 / nova，全为待装二进制，见 381-H）。
- HINT 2 项（rom_location_hint、slot_media_dirs 0 个）。

## ④ 结论

体检可完整跑完并给出可读三态：阻断 3 项全部是"用户未装二进制"，非代码问题；mame 版本探测经 381-S 阈值调整后恢复，体检信息完整度提升。部署就绪判定仍为"三台真跑二进制齐 · 介质目录 0"，与就绪口径一致。
