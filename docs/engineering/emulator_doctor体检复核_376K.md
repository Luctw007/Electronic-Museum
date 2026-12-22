# emulator_doctor 体检复核 376K（docs/emulator_doctor体检复核_376K.md · TASK-376-K）

> TASK-376-K 交付。371-K 的滚动：复核 emulator_doctor 三态体检（含 simh-hp2100 / simh-nova / altair）。

## ① 本轮实测（有进步：371-K 曾整体 SIGTERM）

```
[OK] mame_binary   ...mame.exe ver=（探测失败: '-version' timed out after 15 seconds）
[OK] simh_binary   ...pdp8.exe ver=CPU:PC  ORDATAD(...)      # SIMH 横幅
[OK] stella_binary ...stella.exe ver=（无输出）
[OK] gateway_self_test  网关可正常起停（端口 17338）
[HINT] rom_location_hint ROM 红线：仅提示位置、不自动下载（apple2/simh/a2600）
[OK] slot:fake / slot:fake-slot（native 无二进制要求）
[OK] slot:mame-apple2
[MISSING] slot:simh-altair-8800 third_party\simh\altair8800
[MISSING] slot:simh-hp2100   third_party/simh/hp2100
[MISSING] slot:simh-nova     third_party\simh\nova
[OK] slot:simh-pdp8 / slot:stella
[HINT] slot_media_dirs 介质目录 0 个
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
```

## ② 变化登记

- **体检本体跑完**：371-K 因 WMIC 拦截整体被 SIGTERM、无三态汇总；本轮输出完整 14 项汇总（3 项阻断均为待装二进制，属预期），说明 WMIC 拦截在本轮只影响 mame `-version` 子探测（超时降级为「探测失败」而非杀进程树）。
- 槽位仍 8 个（fake/fake-slot/mame-apple2/simh-pdp8/simh-altair-8800/simh-hp2100/simh-nova/stella），hp2100 与 nova 稳定出现在 MISSING 行（对应 376-I 待装项）。
- 末尾仍出现 WMIC 黑名单拦截提示（环境侧，见 376-R）。

## ③ 结论

- 三态体检：live 4 项（含 gateway_self_test）/ MISSING 3 / 提示 2；阻断项全部是"用户未装二进制"，非代码问题。
- 与 371-K 相比，体检从"无法完成"恢复到"可完成、可读数"，无新增阻断类型。
