# emulator_doctor 体检复核 371K（docs/emulator_doctor体检复核_371K.md · TASK-371-K）

> TASK-371-K 交付。366-J 的滚动：复核 emulator_doctor 三态体检（含 simh-nova、altair）。

## ① 本轮实测状态

- 本轮 `emulator_doctor.py` 被 **SIGTERM**（信号终止），未输出完整三态汇总。
- 根因：emulator_doctor 探测各模拟器二进制版本时走 `subprocess.run([binary, "-version"])`，mame.exe 等二进制内部触发 WMIC.exe，被本机安全策略黑名单拦截 → 进程树 SIGTERM（与 371-R 同一环境侧问题，间歇性）。

## ② 8 槽位三态（沿用 366-J 母本口径）

| 槽位 | 状态 | 说明 |
|---|---|---|
| fake / fake-slot | 就位 | native 后端 |
| mame-apple2 | 就位 | mame.exe（ver 探测超时） |
| simh-pdp8 | 就位 | pdp8.exe（ver 有 SIMH 横幅） |
| stella | 就位 | stella.exe（ver 无输出） |
| simh-altair-8800 / simh-nova / simh-hp2100 | 缺失 | 待用户装二进制 |

## ③ 变化登记

- 三台真跑二进制就位状态无变化；simh-altair-8800 仍缺失；**simh-nova 本轮 371-B 注册后仍缺失（未装二进制，属预期，见 371-I）**。
- 本轮 emulator_doctor 仍因 WMIC 拦截 SIGTERM，并入 371-R 注记。
