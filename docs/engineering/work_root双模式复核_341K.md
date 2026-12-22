# work_root 双模式复核 341K（docs/work_root双模式复核_341K.md · TASK-341-K）

> TASK-341-K 交付。复核 01 线脚本从 D:\work 硬编码改为 work_root.py 自动探测后的双模式门禁结果：
> 正常模式与镜像模式各实跑一次 verify_all，预期均 102/102。**本卡只复核不改造**。

## ① work_root 三优先级摘要

1. `DCM_WORK` 环境变量显式指定；
2. 自动探测（monorepo 根上溯，同时含 06/07/08 线目录之一与 `00_*.md` 交接文档才认定）；
3. 都不可得返回 None → 调用方回退 monorepo 镜像。

## ② 正常模式实跑记录

- `python scripts/verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + rc=0（VALAIDATOR 走 work 根 `02/repo/tools/validate/validate.py`）。

## ③ 镜像模式实跑记录

- `DCM_FORCE_MIRROR=1 python scripts/verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + rc=0（VALIDATOR 走 monorepo 镜像 `02/tools/validate/validate.py`）；跑完恢复 `DCM_FORCE_MIRROR` 为未设。

## ④ 结论

- 两模式一致（均 102/102）、无回归；本卡只复核不改造，未改任何 .py/.gd。

## ⑤ 注意项

- 镜像模式跑完后 `docs/verify_last.json` 为镜像模式结果；本轮已最后以正常模式复跑一次恢复正常模式基线（102/102）。
