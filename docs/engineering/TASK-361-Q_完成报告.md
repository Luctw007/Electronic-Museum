# TASK-361-Q 完成报告

## 任务
维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑。

## 执行
grep 复核 realrun_launch_check.py / emulator_doctor.py 无字面 wmic；复跑 emulator_doctor 观察 SIGTERM。

## 结论
脚本无字面 wmic（0 命中）；WMIC 拦截属子进程链间接触发（emulator_doctor 探测二进制 `-version` 时二进制内部调 WMIC 被黑名单拦截 → SIGTERM）。维持注记不闭环，不改脚本，留待统筹放开策略后补跑。

## 交付物
- docs/WMIC拦截处置落地_361Q.md（新增）。

## 遗留/未做
- realrun_launch_check 与 emulator_doctor 完整三态待 WMIC 黑名单放开后补跑。
