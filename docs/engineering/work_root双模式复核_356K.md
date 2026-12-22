# work_root 双模式复核 356K（docs/work_root双模式复核_356K.md · TASK-356-K）

> TASK-356-K 交付。351-L 的滚动：复核 work_root.py 双模式（正常 + DCM_FORCE_MIRROR=1 镜像）解析回归，登记两模式 rc=0。

## ① work_root 探针（两模式）

- 正常模式：`work_root.resolve_work_root()` → `\\LUCTW\work\`（自动探测命中 work 根）。
- 镜像模式（DCM_FORCE_MIRROR=1）：`resolve_work_root()` 仍 → `\\LUCTW\work\`（DCM_FORCE_MIRROR 不影响 work_root 探测，只影响 verify_all 的 VALIDATOR 选择）。
- 两模式探针均 rc=0。

## ② verify_all 双模式结果

- 正常模式：`结果：103/103 通过` rc=0（完工包 94，VALIDATOR 走 work 根 02/repo/tools/validate）。
- 镜像模式（DCM_FORCE_MIRROR=1）：`结果：102/102 通过` rc=0（完工包 93，VALIDATOR 走 monorepo 镜像 02/tools/validate）。

## ③ 双模式差异登记

- 正常 103 vs 镜像 102，差 1 包（02 线 347 批他线入账 +1 未同步到 01 仓镜像）——**有意设计（镜像滞后）**，两模式均 rc=0 无 FAIL。

## ④ 结论

- 两模式 rc=0、无回归；无绝对路径残留（work_root.py 单一事实源）。
