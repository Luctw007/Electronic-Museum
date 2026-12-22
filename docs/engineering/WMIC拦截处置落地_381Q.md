# WMIC 拦截处置落地 381Q（docs/WMIC拦截处置落地_381Q.md · TASK-381-Q）

> TASK-381-Q 交付。376-R 的滚动：维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑 `realrun_launch_check`。

## ① 现状核查（本轮实测）

- `grep -rn "wmic\|WMIC" scripts gw` → **1 命中**，且该命中是 381-S 新增的注释行（`scripts/emulator_doctor.py:37`，解释 mame 启动等待的成因），**非调用**；代码内不存在任何 WMIC 调用点。
- 跑 `emulator_doctor.py`（93s）末尾仍出现环境提示：

```
PROGRAM BLOCKED BY SECURITY POLICY - The sandbox prevented a program on the
configured Program Blacklist from starting:
  - WMIC.exe (C:\Windows\System32\wbem\WMIC.exe)
This block cannot be approved or bypassed from the current command.
```

- 本轮尝试 `python scripts/realrun_launch_check.py --help` 亦被同一策略拦截（同一条 WMIC 提示），说明真跑握手在策略未放开前**无法取证**。

## ② 影响面（已显著收窄，但未消除）

| 受影响项 | 376-R | 381-Q |
|---|---|---|
| 体检整体 | 可跑完 | 可跑完（14 项 / 3 阻断） |
| mame `-version` | 15s 超时 → 探测失败 | **可读 `0.289 (mame0289)`**（381-S 阈值 45s） |
| 提示噪声 | 末尾一条 | 末尾一条（未变） |
| `realrun_launch_check` | 未跑 | 尝试即被拦截（新增证据） |

- 结论：拦截仍在（环境侧黑名单，01 线无权放开），但已从"杀进程树 / 假阴性"降级为"提示噪声 + 真跑取证受阻"。

## ③ 处置结论（维持注记，不闭环）

1. **不改脚本**：脚本无 WMIC 调用，改脚本无助于绕过策略；为绕策略改探测方式是规避安全策略，不做。
2. **维持注记**：本卡结论仍为"不闭环"，`docs/defects` 不新增档案（非代码缺陷）。
3. **留待统筹**：放开 WMIC 黑名单后补跑 `python scripts/realrun_launch_check.py` 取真跑证据，再由统筹决定是否销注记。

## ④ 三条处置路径（沿用 366-Q / 371-R / 376-R，推荐不变）

1. **放开策略后补跑**（推荐，一次性解决，处置权在统筹/用户）。
2. 改探测口径为纯 Python 标准库（可选增强；涉及证据口径变更，不擅改）。
3. 维持注记（当前采用）。

## ⑤ 结论

WMIC 拦截维持注记、不闭环；影响面继续收窄（mame 版本已可读），真跑取证仍受阻，交统筹。
