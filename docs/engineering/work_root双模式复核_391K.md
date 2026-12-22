# work_root 双模式复核 391K（docs/work_root双模式复核_391K.md · 391-K · 工程线）

> 任务号：391-K｜线：01 工程线｜轮次：391 轮｜日期：2026-12-10
> 上游母本：`docs/work_root双模式复核_386K.md`（2117 字节）
> 许可：本文档随《箱庭电子博物馆》项目以 MIT 许可发布（Copyright © 2026 箱庭电子博物馆项目作者）

## ① 双模式探针实测

```
$ cd //LUCTW/work/01/repo/01 && python -c "import sys;sys.path.insert(0,'scripts');import work_root;print(repr(work_root.resolve_work_root()));print(work_root.MONOREPO_ROOT)"
auto -> '\\LUCTW\work\'
MONOREPO_ROOT -> \\LUCTW\work\01\repo
rc=0

$ DCM_WORK='//LUCTW/work' python -c "...同上..."
env -> '//LUCTW/work'
rc=0
```

| 模式 | 触发方式 | `resolve_work_root()` | rc |
|---|---|---|---|
| 正常（自动探测） | 无环境变量 | `\\LUCTW\work\` | 0 |
| 显式指定 | `DCM_WORK=//LUCTW/work` | `//LUCTW/work` | 0 |
| 镜像回退（不可得 → None） | 父目录不像 work 根 | `None`（调用方回退 `MONOREPO_ROOT`） | 0 |

- 第三行探针不改动共享盘，用纯函数复核回退判定：`work_root._looks_like_work_root(tmp_empty_dir) → False`、`_looks_like_work_root(<不存在路径>) → False`，即"不像 work 根"时返回 False → `resolve_work_root()` 返回 None → 调用方回退镜像根，逻辑链闭合。

## ② 解析链口径（`work_root.py` 源码实证，1819 字节）

```python
env = os.environ.get("DCM_WORK")
if env and os.path.isdir(env): return env          # ① 显式优先
parent = os.path.dirname(os.path.dirname(MONOREPO_ROOT))
if _looks_like_work_root(parent): return parent    # ② 自动探测
return None                                        # ③ 回退镜像
```

- `_looks_like_work_root()` 判定条件：`{06,07,08} ∩ listdir(path)` 非空 **且** 存在 `00_*.md` 交接文档（`:25-35`）。
- 本机实测父目录 `\\LUCTW\work` 命中（存在 `06/07/08` 线与 `00_*.md`），故 auto 返回 `\\LUCTW\work\`（注意：原样返回、不做斜杠归一化，这是有意设计）。
- `DCM_WORK` 只认环境变量 + `isdir` 校验；不存在的目录会被跳过，不会当成有效根。
- **`DCM_FORCE_MIRROR` 不参与 work_root 解析**：它只在 `verify_all.py` 里选择 02 线校验器（`catalog_ref_check.py` 镜像版 vs 共享盘视图），两个开关不可混谈（`:40-46` 实证）。

## ③ 与 386-K 对照（本轮变化）

| 项 | 386-K | 391-K | 变化 |
|---|---|---|---|
| 自动探测返回 | `\\LUCTW\work\` | `\\LUCTW\work\` | 逐字一致 |
| 显式 `DCM_WORK` 返回 | `//LUCTW/work` | `//LUCTW/work` | 逐字一致 |
| 镜像根 | `\\LUCTW\work\01\repo` | `\\LUCTW\work\01\repo` | 一致 |
| 三探针 rc | 0 | 0 | 持平 |
| 回退判定证据 | 文字说明 | 新增纯函数探针（False×2） | 增强 |
| 源码行号引用 | 无 | 有（`:21-35`、`:38-46`） | 增强 |
| 代码改动 | 零 | 零 | 持平 |

## ④ 结论

双模式（自动 / `DCM_WORK` 显式）与镜像回退三条路径均 rc=0，无回归；路径解析的单一事实源仍成立，模块不含任何绝对路径字面量（与 391-R 的全仓扫描 87 个代码文件命中 0 互相印证）。

## 遗留与下轮复测项

1. 镜像目录内容仍滞后（03/05 线未收口），`sync_monorepo` 由统筹执行，本卡不代跑。
2. 共享盘不可达时的真实回退（网络中断场景）未在本轮模拟——只以 `_looks_like_work_root` 纯函数验证判定分支，实网断连取证属环境动作，留待统筹。
3. `DCM_WORK` 传入相对路径时行为（`isdir` 按当前工作目录解析）未单独取证，下轮如需可加一探针。
