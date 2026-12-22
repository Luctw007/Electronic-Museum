# work_root 双模式复核 386K（docs/work_root双模式复核_386K.md · TASK-386-K）

> TASK-386-K 交付。381-K 的滚动：复核 `scripts/work_root.py` 的双模式解析回归，登记两模式 rc=0。

## ① 双模式探针实测

| 模式 | 触发方式 | `resolve_work_root()` | rc |
|---|---|---|---|
| 正常（自动探测） | 无环境变量 | `\\LUCTW\work\` | 0 |
| 显式指定 | `DCM_WORK=//LUCTW/work` | `//LUCTW/work` | 0 |
| 镜像根（回退基准） | `MONOREPO_ROOT` 常量 | `\\LUCTW\work\01\repo` | 0 |

```
$ python -c "...work_root.resolve_work_root()..."        # 自动
auto -> '\\LUCTW\work\\'
MONOREPO_ROOT -> \\LUCTW\work\01\repo
rc=0

$ DCM_WORK='//LUCTW/work' python -c "...同上..."          # 显式
env -> '//LUCTW/work'
rc=0
```

## ② 解析链口径（保持 376-L / 381-K 校正结论）

- `work_root.py` **只读 `DCM_WORK`**；`DCM_FORCE_MIRROR` 不参与 work_root 解析，它的作用对象是 `verify_all.py` 选择 02 线校验器（镜像优先 vs 共享盘优先）。两个开关不可混为一谈。
- 自动探测判定依据：work 根下存在 `06/` `07/` `08/` 子目录与 `00_*.md` 标记；本机实测命中 `\\LUCTW\work\`，与 `06/RUN-08_现场交接.md` 的实际存在相符。
- 无 work 根时（CI runner / GitHub 克隆）`resolve_work_root()` 返回 None，调用方回退到 `MONOREPO_ROOT = \\LUCTW\work\01\repo` 的仓内镜像。
- 返回值**原样透出、不做归一化**（正/反斜杠不互换），这是有意设计：调用方各自按需归一，避免 work_root 越权改写用户输入。

## ③ 本轮回归判断

- 386 轮零代码改动，`work_root.py` 未触碰；三探针返回串与 381-K 逐字一致。
- 该模块 HEAD 区明确"不含任何绝对路径字面量"，与 386-R 的全仓绝对路径扫描（代码命中 0）互相印证。
- 镜像目录内容仍滞后（03/05 线未收口），`sync_monorepo` 由统筹执行，本卡不代跑。

## ④ 结论

双模式（自动 / `DCM_WORK` 显式）与镜像回退三路径均 rc=0，无回归、无遗留；路径解析的单一事实源仍成立。
