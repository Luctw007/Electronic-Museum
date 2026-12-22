# work_root 双模式复核 381K（docs/work_root双模式复核_381K.md · TASK-381-K）

> TASK-381-K 交付。376-L 的滚动：复核 `scripts/work_root.py` 的双模式解析回归，登记两模式 rc=0。

## ① 双模式探针实测

| 模式 | 触发方式 | `resolve_work_root()` | rc |
|---|---|---|---|
| 正常（自动探测） | 无环境变量 | `\\LUCTW\work\` | 0 |
| 显式指定 | `DCM_WORK=//LUCTW/work` | `//LUCTW/work` | 0 |
| 镜像根（回退基准） | `MONOREPO_ROOT` 常量 | `\\LUCTW\work\01\repo` | 0 |

```
正常模式 resolve_work_root -> \\LUCTW\work\
DCM_WORK 显式模式 -> //LUCTW/work
MONOREPO_ROOT -> \\LUCTW\work\01\repo
RC=0
```

## ② 解析链口径（对 371-L 措辞的继续校正）

- `work_root.py` **只读 `DCM_WORK`**；`DCM_FORCE_MIRROR` 不参与 work_root 解析，它的作用对象是 `verify_all.py` 选择 02 线校验器（镜像优先 vs 共享盘优先）。两个开关不可混为一谈，376-L 已纠正，本轮保持。
- 自动探测判定依据：work 根下存在 `06/` `07/` `08/` 子目录与 `00_*.md` 标记（本机实测命中 `\\LUCTW\work\`）。
- 无 work 根时（CI runner / GitHub 克隆）`resolve_work_root()` 返回 None，调用方回退到 `MONOREPO_ROOT = \\LUCTW\work\01\repo` 的仓内镜像。

## ③ 本轮回归判断

- 381 轮唯一代码改动为 `scripts/emulator_doctor.py` 的探测阈值，未触碰路径解析；`work_root.py` 本轮零改动。
- 三探针全部 rc=0，返回串与 376-L 逐字一致（含正/反斜杠原样返回，不做归一化——这是有意的：调用方各自按需归一，避免 work_root 越权改写用户输入）。
- 镜像目录内容仍滞后（03/05 线未收口），`sync_monorepo` 由统筹执行，见 381-R。

## ④ 结论

双模式（自动 / `DCM_WORK` 显式）与镜像回退三路径均 rc=0，无回归、无遗留。
