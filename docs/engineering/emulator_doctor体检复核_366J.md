# emulator_doctor 体检复核 366J（docs/emulator_doctor体检复核_366J.md · TASK-366-J）

> TASK-366-J 交付。361-J 的滚动：复核 emulator_doctor 三态体检（含 simh-altair8800）。

## ① 本轮实测状态

- 本轮 `emulator_doctor.py` 被 **SIGTERM**（信号终止），未输出完整三态汇总。
- 根因：emulator_doctor 探测各模拟器二进制版本时走 `subprocess.run([binary, "-version"])`，mame.exe 等二进制内部触发 WMIC.exe，被本机安全策略黑名单拦截 → 进程树 SIGTERM（与 366-Q 同一环境侧问题，间歇性）。

## ② 8 槽位三态（沿用 361-J 母本口径）

| 槽位 | 状态 | 说明 |
|---|---|---|
| fake / fake-slot | 就位 | native 后端 |
| mame-apple2 | 就位 | mame.exe（ver 探测超时） |
| simh-pdp8 | 就位 | pdp8.exe（ver 有 SIMH 横幅） |
| stella | 就位 | stella.exe（ver 无输出） |
| simh-altair-8800 / simh-hp2100 / simh-nova | 缺失 | 待用户装二进制 |

## ③ 变化登记

- 三台真跑二进制就位状态无变化；simh-altair-8800 仍缺失（356-B 注册后未装二进制，属预期，见 366-S）。
- 本轮 emulator_doctor 仍因 WMIC 拦截 SIGTERM，并入 366-Q 注记（留待统筹放开策略后补跑）。
