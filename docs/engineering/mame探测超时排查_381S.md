# mame 探测超时排查 381S（docs/mame探测超时排查_381S.md · TASK-381-S）

> TASK-381-S 交付。排查 376-T 登记的环境侧 mame 探测超时：定位成因（阈值过小 / 环境依赖 / 网络 IO），并做阈值的最小调整。

## ① 现象复现

```
# 调整前（15s 阈值）
[OK] mame_binary  ...\third_party\mame\mame.exe ver=（探测失败: Command '[...mame.exe, -version]' timed out after 15 seconds）
[OK] slot:mame-apple2 ...同一条超时
# 体检总耗时 57s，仍在末尾出现 WMIC 黑名单拦截提示
```

## ② 直接测量（绕开 doctor，单测二进制）

| # | 超时上限 | 实测耗时 | rc | 输出 |
|---|---|---|---|---|
| 1 | 30s | 30.89s（≤30 边缘命中，输出仍返回） | 0 | `0.289 (mame0289)` |
| 2 | 60s | 31.35s | 0 | `0.289 (mame0289)` |
| 3 | 60s | 30.92s | 0 | `0.289 (mame0289)` |

- 三次稳定在 **30.9~31.4s**，且**第二次仍 31s**（排除"首次冷加载"解释：`third_party/mame/mame.exe` 316,431,360 字节，若为磁盘冷读，重复调用应显著加速）。
- 结论：mame.exe 每次启动都要经历约 30s 的**固定等待**，随后正常打印版本并 rc=0。二进制本身完好。

## ③ 根因判定

| 候选成因 | 证据 | 判定 |
|---|---|---|
| 阈值过小（15s < 31s） | 反证：把上限提到 60s 即可正常返回 | **主因（直接原因）** |
| 环境侧 WMIC 黑名单 | doctor 与 realrun 均在同一时点弹出 WMIC 拦截提示；30s 与常见策略超时/重试窗口吻合 | **高度相关（诱因）**，是否唯一成因待放开策略后复测 |
| 网络/IO 抖动 | 三次耗时差异仅 0.5s，且重复调用不加速 | 排除 |
| 缺失依赖 / DLL | rc=0 且有正确版本串 | 排除 |

- 诚实标注：把"mame 启动等待 30s"归因于 WMIC 是**相关性推断**，证据是同期拦截提示与 try 次数吻合，但未在放开策略下做过对照，故标 **[需核实]**。

## ④ 最小调整（已落地，单文件可回滚）

```python
# scripts/emulator_doctor.py
PROBE_TIMEOUT = 15.0                                    # 其余二进制维持 15s
MAME_PROBE_TIMEOUT = float(os.environ.get("DCM_MAME_PROBE_TIMEOUT", "45") or "45")
def probe_timeout_for(path):                            # 按可执行文件名选阈值
    return MAME_PROBE_TIMEOUT if "mame" in os.path.basename(path or "").lower() else PROBE_TIMEOUT
def probe_version(binary, timeout: float = PROBE_TIMEOUT): ...  # timeout 参数化
```

- 只影响 mame 两项探测（`mame_binary`、`slot:mame-apple2`），simh / stella 仍 15s，不改变 FAIL 判定语义（探测失败仍只降级、不计 rc）。
- 调整后实测：`ver=0.289 (mame0289)`，体检 14 项 / 3 阻断，耗时 93s（多出的 36s 即两次 mame 探测从"15s 超时"变为"31s 成功"）。

## ⑤ 结论

超时的直接原因是**阈值小于真实探测耗时**（15s < ~31s），诱因为环境侧 WMIC 拦截造成的约 30s 固定等待，非网络/IO、非二进制损坏。已做阈值最小调整（mame 45s，可 env 覆盖），体检恢复可读；WMIC 拦截本身仍由 381-Q 挂账统筹处置。
