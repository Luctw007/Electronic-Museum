# work_root 双模式复核 371L（docs/work_root双模式复核_371L.md · TASK-371-L）

> TASK-371-L 交付。366-K 的滚动：复核 work_root.py 双模式解析回归，登记两模式 rc=0。

## ① 双模式探针实测

| 模式 | resolve_work_root() | rc |
|---|---|---|
| 正常 | `\\LUCTW\work\` | 0 |
| 镜像（DCM_FORCE_MIRROR=1） | `\\LUCTW\work\` | 0 |

- 本机无镜像目录，镜像模式回退到 work 根（镜像优先、work 根回退逻辑），两模式 rc=0，解析无回归。

## ② 门禁佐证

- 正常模式 verify_all 全绿（98 完工包）；镜像滞后沿用 366-K 登记（2 包，待 sync_monorepo）。

## ③ 与 366-K 母本对照

- 366-K 双模式探针均 rc=0（均 resolve 到 \\LUCTW\work\）；本轮实测一致，无漂移。

## ④ 结论

- work_root 双模式解析 rc=0，无回归。
