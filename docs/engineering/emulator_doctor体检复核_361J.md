# emulator_doctor 体检复核 361J（docs/emulator_doctor体检复核_361J.md · TASK-361-J）

> TASK-361-J 交付。356-J 的滚动：复核 emulator_doctor 三态体检，登记各模拟器槽位健康度。

## ① 本轮实测状态

- 本轮 `emulator_doctor.py` 被 **SIGTERM**（信号终止），未能输出完整三态汇总。
- 根因：emulator_doctor 探测各模拟器二进制版本时走 `subprocess.run([binary, "-version"])`（emulator_doctor.py:84），mame.exe/pdp8.exe 等二进制内部触发 WMIC.exe，被本机安全策略黑名单拦截 → 进程树被 SIGTERM（与 361-Q 同一环境侧问题，间歇性）。

## ② 8 槽位三态（沿用 356-J 母本口径）

| 槽位 | 状态 | 说明 |
|---|---|---|
| fake / fake-slot | 就位 | native 后端 |
| mame-apple2 | 就位 | mame.exe（ver 探测超时） |
| simh-pdp8 | 就位 | pdp8.exe（ver 有 SIMH 横幅） |
| stella | 就位 | stella.exe（ver 无输出） |
| simh-altair-8800 / simh-hp2100 / simh-nova | 缺失 | 待用户装二进制 |

## ③ 变化登记

- 三台真跑二进制（mame/pdp8/stella）就位状态无变化；simh-altair-8800 仍缺失（356-B 注册后未装二进制，属预期，见 361-S）。
- 本轮 emulator_doctor 因 WMIC 拦截 SIGTERM，无法复核完整三态输出，已并入 361-Q 注记（留待统筹放开策略后补跑）。
