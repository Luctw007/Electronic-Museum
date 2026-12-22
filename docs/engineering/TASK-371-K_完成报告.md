# TASK-371-K 完成报告

## 任务
复核 emulator_doctor 三态体检结果（含 simh-nova、altair）。

## 执行
跑 emulator_doctor.py，观察三态输出。

## 结论
本轮 emulator_doctor 仍被 SIGTERM（探测二进制 -version 触发 WMIC 被黑名单拦截，间歇性环境侧问题），未输出完整三态；沿用 366-J 母本口径：三台真跑 + fake 就位，simh-altair-8800/simh-nova/simh-hp2100 缺失待装（nova 为 371-B 注册后未装二进制，属预期）。

## 交付物
- docs/emulator_doctor体检复核_371K.md（新增）。

## 遗留/未做
- emulator_doctor 完整三态待 WMIC 黑名单放开后补跑（并入 371-R 注记）；缺失槽位待用户装二进制。
