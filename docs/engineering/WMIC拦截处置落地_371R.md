# WMIC 拦截处置落地 371R（docs/WMIC拦截处置落地_371R.md · TASK-371-R）

> TASK-371-R 交付。366-Q 的滚动：维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑。

## ① 现状核查

- `scripts/realrun_launch_check.py`、`scripts/emulator_doctor.py` 均无字面 wmic/WMIC 引用（grep 0 命中）。
- WMIC.exe 拦截属子进程链间接触发：emulator_doctor 探测二进制版本 `subprocess.run([binary, "-version"])`，mame.exe 等二进制内部调 WMIC 被安全策略黑名单拦截 → 进程 SIGTERM。
- 本轮复现：emulator_doctor 被 SIGTERM（371-K 已登记）；realrun_launch_check 仍无法复跑。

## ② 处置结论

- 维持注记不闭环：脚本无字面 wmic，不改脚本；拦截属环境侧黑名单，留待统筹放开策略后补跑。

## ③ 三条处置路径（沿用 366-Q）

1. 放开 WMIC 黑名单策略后补跑（推荐）。
2. 改脚本用纯 Python 标准库替代二进制 `-version` 探测（可选增强，不擅改）。
3. 维持注记（当前）。
