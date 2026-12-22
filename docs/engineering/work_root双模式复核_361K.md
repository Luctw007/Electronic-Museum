# work_root 双模式复核 361K（docs/work_root双模式复核_361K.md · TASK-361-K）

> TASK-361-K 交付。356-K 的滚动：复核 work_root.py 双模式（正常 + DCM_FORCE_MIRROR=1 镜像）解析回归，登记两模式 rc=0。

## ① 双模式结果

| 模式 | verify_all 结果 | 完工包 | rc |
|---|---|---|---|
| 正常 | 104/104 通过 | 95 | 0 |
| 镜像（DCM_FORCE_MIRROR=1） | 102/102 通过 | 93 | 0 |

## ② 差异登记

- 正常 95 包 vs 镜像 93 包，**差 2 包**（356 轮差 1 包，本轮扩大到 2）——镜像仓落后他线入账的完工包，属有意设计，待 sync_monorepo 补齐。
- work_root.py 双模式解析均 rc=0，无回归。

## ③ 结论

- 双模式 rc=0；镜像滞后由 356 轮 1 包扩大到本轮 2 包，登记待 sync_monorepo。
