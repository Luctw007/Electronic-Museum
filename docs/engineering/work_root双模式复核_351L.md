# work_root 双模式复核 351L（docs/work_root双模式复核_351L.md · TASK-351-L）

> TASK-351-L 交付。346-K v2 的滚动（v3）：复核 work_root 双模式（正常共享盘 / DCM_FORCE_MIRROR 镜像）下 verify_all 结果，确认无绝对路径残留、无回归。

## ① 正常模式结果

- `python scripts/verify_all.py --daily --cache` → `结果：103/103 通过` rc=0（完工包 94，VALIDATOR 走 work 根 02/repo/tools/validate）。

## ② 镜像模式结果

- `DCM_FORCE_MIRROR=1 python scripts/verify_all.py --daily --cache` → `结果：102/102 通过` rc=0（完工包 93，VALIDATOR 走 monorepo 镜像 02/tools/validate）；跑完恢复 DCM_FORCE_MIRROR 未设，并最后以正常模式复跑恢复基线。

## ③ 双模式差异登记

- 正常 103/103（94 包）vs 镜像 102/102（93 包），差 1 包——02 线 347 批他线入账 +1 完工包已入 work 根，尚未同步到 01 仓 monorepo 镜像。**判「有意设计」**（镜像滞后属预期，非 work_root 探测回归）；两模式均 rc=0 无 FAIL。

## ④ 无绝对路径残留核对

- work_root.py 为路径单一事实源，脚本均经 work_root 解析，无绝对路径硬编码（见 351-S）。

## ⑤ 结论

- 两模式均 rc=0、无 FAIL；包数差 1 为镜像滞后（有意设计），非回归。
