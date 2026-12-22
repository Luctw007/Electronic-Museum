# WMIC 拦截处置落地 391Q（docs/WMIC拦截处置落地_391Q.md · 391-Q · 工程线）

> 任务号：391-Q｜线：01 工程线｜轮次：391 轮｜日期：2026-12-10
> 上游母本：`docs/WMIC拦截处置落地_386Q.md`（2891 字节）
> 许可：本文档随《箱庭电子博物馆》项目以 MIT 许可发布（Copyright © 2026 箱庭电子博物馆项目作者）

## ① 现状核查（本轮实测）

```
$ grep -rn "wmic\|WMIC" scripts gw --include=*.py    → 命中 1 处，count=1
scripts/emulator_doctor.py:37:# TASK-381-S：mame.exe（316 MB）启动阶段有约 30s 的固定等待（WMIC 被安全策略拦截后
```

- 唯一命中是 **381-S 留下的注释行**，解释 mame 启动等待的成因，**非调用**；代码内仍无任何 WMIC 调用点。
- 跑 `emulator_doctor.py` 与 `realrun_launch_check.py`，输出尾部仍出现环境侧提示：

```
PROGRAM BLOCKED BY SECURITY POLICY - The sandbox prevented a program on the
configured Program Blacklist from starting:
  - WMIC.exe (C:\Windows\System32\wbem\WMIC.exe)
This block cannot be approved or bypassed from the current command.
```

- `realrun_launch_check.py` 本轮实测：`汇总：三台×N 步，FAIL 0 处（全 PASS 则 rc=0）`、rc=0，拦截提示同时出现在尾部。

## ② 影响面（与 386-Q 对照）

| 受影响项 | 386-Q | 391-Q | 变化 |
|---|---|---|---|
| 体检整体 | 可跑完（14 项 / 3 阻断） | 可跑完（14 项 / 3 阻断） | 持平 |
| mame `-version` | 可读 `0.289 (mame0289)` | **45s 阈值下探测失败**；直测 117~129s 后成功返回 `0.289` | 退化（见 ③） |
| 提示噪声 | 末尾一条 | 末尾一条（未变） | 持平 |
| `realrun_launch_check` | 跑完 FAIL 0 rc=0，拦截提示仍在 | 同 | 持平 |
| 体检耗时 | 未记 | 默认阈值 3m18s / 180s 阈值 4m14s | 新增量化 |

- 关键限定（沿用）：`realrun_launch_check.py` 头注写明「**不 Popen 任何真实模拟器进程**」，只做 `launch_device --dry-run`、`--check-binary`、`doctor` 三类只读探针。rc=0 只证明"启动参数与二进制路径核对通过"，**不构成真跑握手证据**，不能据此销注记。

## ③ 本轮新事实：WMIC 拦截与 mame 等待的关系（重要）

- `emulator_doctor.py:37-41` 的注释是 381-S 的判断："mame.exe（316 MB）启动阶段有约 30s 的固定等待（WMIC 被安全策略拦截后降级），15s 阈值必然判探测失败"，据此把 mame 阈值单列到 45s。
- 391 轮实测反证该判断的**阈值部分**：同一台机、同一脚本，mame `-version` 连测 4 次 wall = 54.65s（被 45s 截断）/ 117.50s / 119.42s / 129.18s，**全部最终成功返回 `0.289 (mame0289)`**。
- 因此：45s 阈值不足的**主因是 316 MB 二进制在共享盘上的进程加载 IO（含可能的 AV 扫描）**，而不是"WMIC 拦截导致 30s 固定等待"。WMIC 拦截仍存在（附注于输出尾部），但它不是 mame 耗时的支配项——详见 `docs/mame等待成因排查_391S.md`。
- 该结论**不改变 WMIC 注记状态**（仍不闭环），只修正"mame 等待归因于 WMIC"的历史表述。

## ④ 处置结论（维持注记，不闭环）

1. **不改脚本**：脚本无 WMIC 调用，改脚本无助于绕过策略；为绕策略改探测方式是规避安全策略，不做。
2. **维持注记**：本卡结论仍为"不闭环"；`docs/defects` 不新增档案（非代码缺陷，见 391-C）。
3. **留待统筹**：放开 WMIC 黑名单后补跑真实拉起（非 dry-run）握手并取证据，再由统筹决定是否销注记。

## ⑤ 三条处置路径（沿用 366-Q / 371-R / 376-R / 381-Q / 386-Q，推荐不变）

| # | 路径 | 说明 | 状态 |
|---|---|---|---|
| 1 | 放开策略后补跑（**推荐**） | 一次性解决，处置权在统筹/用户 | 未执行 |
| 2 | 改探测口径为纯 Python 标准库 | 可选增强；涉及证据口径变更，不擅改 | 未执行 |
| 3 | 维持注记 | 当前采用 | **已采用** |

## ⑥ 与 386-Q 对照（本轮变化）

| 项 | 386-Q | 391-Q |
|---|---|---|
| WMIC 代码命中 | 1（注释） | 1（注释，行号仍为 37） |
| 拦截提示 | 有 | 仍有 |
| realrun 探针 | rc=0、FAIL 0 | 同 |
| mame 归因 | "约 30s 固定等待（WMIC 拦截后降级）" | **修正**：主因为共享盘 316 MB 加载 IO，实测 117~129s |
| 体检耗时 | 未记 | 3m18s / 4m14s |

## 遗留与下轮复测项

1. WMIC 黑名单放开：统筹/用户侧动作；放开后补跑真实拉起握手并回填本卡（不代做）。
2. `emulator_doctor.py:37-39` 的历史注释已与实测不符（30s / WMIC 归因）：属代码注释修订，需单开卡，本卡不改代码。
3. mame 阈值建议默认 `DCM_MAME_PROBE_TIMEOUT=180`（391-S）。
