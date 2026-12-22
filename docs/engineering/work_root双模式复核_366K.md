# work_root 双模式复核 366K（docs/work_root双模式复核_366K.md · TASK-366-K）

> TASK-366-K 交付。361-K 的滚动：复核 work_root.py 双模式（正常 + DCM_FORCE_MIRROR=1 镜像）解析回归，登记两模式 rc=0。

## ① 双模式探针实测

| 模式 | resolve_work_root() | rc |
|---|---|---|
| 正常 | `\\LUCTW\work\` | 0 |
| 镜像（DCM_FORCE_MIRROR=1） | `\\LUCTW\work\` | 0 |

- 本机无镜像目录，镜像模式回退到 work 根（与 work_root.py 的"镜像优先、work 根回退"逻辑一致），两模式 rc=0，解析无回归。

## ② 门禁佐证

- 正常模式 verify_all **106/106 rc=0**（97 完工包）；镜像模式沿用 361-K 口径（镜像滞后 2 包，待 sync_monorepo 补齐）。

## ③ 结论

- work_root 双模式解析 rc=0，无回归；镜像滞后仍待 sync_monorepo（沿用 361-K 登记）。
