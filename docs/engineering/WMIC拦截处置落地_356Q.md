# WMIC 拦截处置落地 356Q（docs/WMIC拦截处置落地_356Q.md · TASK-356-Q）

> TASK-356-Q 交付。351-R 的滚动：维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑 realrun_launch_check。

## ① 处置结论（沿用 351-R）

- 脚本 `realrun_launch_check.py` 无字面 wmic/WMIC（grep 0 命中，import 仅 os/subprocess/sys），拦截属环境侧黑名单（子进程链间接触发）——维持注记不闭环，留待统筹/用户侧放开 WMIC.exe 黑名单后补跑。

## ② 同类依赖复查

- launch_lib.py / emulator_doctor.py 亦无字面 WMIC（0 命中）。

## ③ 处置后注记滚动

- 拦截未解除、realrun_launch_check 未补跑；三台决策链干跑 + altair 干跑均 rc=0 不受影响。

## ④ 结论

- 维持注记不闭环，不擅自改安全策略/脚本。
