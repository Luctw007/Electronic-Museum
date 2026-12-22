# WMIC 拦截处置落地 376R（docs/WMIC拦截处置落地_376R.md · TASK-376-R）

> TASK-376-R 交付。371-R 的滚动：维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑。

## ① 现状核查（本轮实测）

- `grep -rn "wmic\|WMIC"` 于 `scripts/`、`gw/`：**0 命中**——脚本无字面 WMIC 引用，拦截属子进程链间接触发。
- 本轮 `emulator_doctor.py` 运行末尾再次出现系统提示：

```
PROGRAM BLOCKED BY SECURITY POLICY - The sandbox prevented a program on the
configured Program Blacklist from starting:
  - WMIC.exe (C:\Windows\System32\wbem\WMIC.exe)
This block cannot be approved or bypassed from the current command.
```

- 触发路径确认：doctor / emulator 探测二进制版本走 `subprocess.run([binary, "-version"])`，mame.exe 内部调 WMIC → 被安全策略黑名单拦截。本轮表现为 **mame `-version` 15s 超时 + 末尾策略提示**，而非 371-K 的整进程 SIGTERM。

## ② 处置结论

- **维持注记不闭环**：脚本无字面 wmic，不改脚本；拦截为环境侧黑名单，01 线无权放开，留待统筹放开策略后补跑 `realrun_launch_check.py`。
- 影响面收窄：体检本体已能跑完并给出 14 项三态（见 376-K），真正受影响的只有 mame 版本探测一项，且已按"探测失败"降级、不判 FAIL。

## ③ 三条处置路径（沿用 366-Q/371-R，本轮推荐不变）

1. 放开 WMIC 黑名单策略后补跑（推荐，一次性解决）。
2. 改脚本以纯 Python 标准库替代二进制 `-version` 探测（可选增强；涉及探测口径变更，不擅改）。
3. 维持注记（当前）。

## ④ 结论

- 注记维持；本轮无新增证据表明需要改代码，处置权在统筹/用户侧。
