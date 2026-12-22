# WMIC 拦截处置落地 386Q（docs/WMIC拦截处置落地_386Q.md · TASK-386-Q）

> TASK-386-Q 交付。381-Q 的滚动：维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑 `realrun_launch_check`。

## ① 现状核查（本轮实测）

- `grep -rn "wmic\|WMIC" scripts gw` → **1 命中**，且是 381-S 留下的注释行（`scripts/emulator_doctor.py:37`，解释 mame 启动等待的成因），**非调用**；代码内仍无任何 WMIC 调用点。
- 跑 `emulator_doctor.py`，末尾仍出现环境侧提示：

```
PROGRAM BLOCKED BY SECURITY POLICY - The sandbox prevented a program on the
configured Program Blacklist from starting:
  - WMIC.exe (C:\Windows\System32\wbem\WMIC.exe)
This block cannot be approved or bypassed from the current command.
```

- 本轮尝试 `realrun_launch_check.py` 有新读数：脚本**跑完并返回 rc=0**，`汇总：三台×N 步，FAIL 0 处`，但同一条 WMIC 拦截提示依旧出现在输出尾部。与 381-Q 的"尝试即被拦截"相比，本轮不再中断，**但拦截本身未消除**。

## ② 影响面（与 381-Q 对照）

| 受影响项 | 381-Q | 386-Q |
|---|---|---|
| 体检整体 | 可跑完（14 项 / 3 阻断） | 可跑完（同） |
| mame `-version` | 可读 `0.289 (mame0289)` | 可读 `0.289 (mame0289)` |
| 提示噪声 | 末尾一条 | 末尾一条（未变） |
| `realrun_launch_check` | 尝试即被拦截 | 跑完 FAIL 0 rc=0，拦截提示仍在 |

- 关键限定：`realrun_launch_check.py` 头注写明"**不 Popen 任何真实模拟器进程**"，只做 `launch_device --dry-run`、`--check-binary`、`doctor` 三类只读探针。因此 rc=0 只证明"启动参数与二进制路径核对通过"，**不构成真跑握手证据**，不能据此销注记。
- 结论：拦截仍在（环境侧黑名单，01 线无权放开），影响面维持"提示噪声 + 真跑取证受阻"，较 381-Q 无实质变化。

## ③ 处置结论（维持注记，不闭环）

1. **不改脚本**：脚本无 WMIC 调用，改脚本无助于绕过策略；为绕策略改探测方式是规避安全策略，不做。
2. **维持注记**：本卡结论仍为"不闭环"，`docs/defects` 不新增档案（非代码缺陷，见 386-C）。
3. **留待统筹**：放开 WMIC 黑名单后补跑真实拉起（非 dry-run）的握手并取证据，再由统筹决定是否销注记。

## ④ 三条处置路径（沿用 366-Q / 371-R / 376-R / 381-Q，推荐不变）

1. **放开策略后补跑**（推荐，一次性解决，处置权在统筹/用户）。
2. 改探测口径为纯 Python 标准库（可选增强；涉及证据口径变更，不擅改）。
3. 维持注记（当前采用）。

## ⑤ 结论

WMIC 拦截维持注记、不闭环；本轮新增"realrun 探针可跑完但仍是只读核对"这一事实，避免把 rc=0 误读为真跑就绪。处置权在统筹。
