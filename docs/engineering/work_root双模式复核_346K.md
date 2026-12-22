# work_root 双模式复核 346K（docs/work_root双模式复核_346K.md · TASK-346-K）

> TASK-346-K 交付。341-K 的滚动复核（v2）：重复核 work_root.py 自动探测后的双模式门禁结果，均预期 102/102。只复核不改造。

## ① work_root 三优先级摘要

1. `DCM_WORK` 环境变量显式指定；2. 自动探测（monorepo 根上溯，同时含 06/07/08 线目录之一与 `00_*.md` 交接文档才认定）；3. 都不可得返回 None → 调用方回退 monorepo 镜像。

## ② 正常模式实跑记录

- `python scripts/verify_all.py --daily --cache` → `结果：102/102 通过` rc=0（VALIDATOR 走 work 根 `02/repo/tools/validate/validate.py`）。

## ③ 镜像模式实跑记录

- `DCM_FORCE_MIRROR=1 python scripts/verify_all.py --daily --cache` → `结果：102/102 通过` rc=0（VALIDATOR 走 monorepo 镜像 `02/tools/validate/validate.py`）；跑完恢复 DCM_FORCE_MIRROR 未设，并最后以正常模式复跑一次恢复正常基线。

## ④ 无上溯推导回归注记段

- 本轮起 01 线脚本不再存在 `D:\work` 硬编码，探测无上溯推导回归；两模式 VALIDATOR 落点正确（work 根 `02/repo/tools/validate` 与 monorepo 镜像 `02/tools/validate`），两模式均 102/102 无回归。

## ⑤ 结论

- 两模式一致、无回归；只复核不改造，未改任何 .py/.gd。
