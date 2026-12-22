# work_root 双模式复核 376L（docs/work_root双模式复核_376L.md · TASK-376-L）

> TASK-376-L 交付。371-L 的滚动：复核 work_root.py 双模式解析回归，登记两模式 rc=0。

## ① 双模式探针实测

| 模式 | 触发方式 | resolve_work_root() | rc |
|---|---|---|---|
| 正常（自动探测） | 无环境变量 | `\\LUCTW\work\` | 0 |
| 显式指定 | `DCM_WORK=//LUCTW/work` | `//LUCTW/work` | 0 |
| 镜像校验器 | `DCM_FORCE_MIRROR=1` | `\\LUCTW\work\` | 0 |

```
正常模式 resolve_work_root -> \\LUCTW\work\
DCM_WORK 显式模式 -> //LUCTW/work
DCM_FORCE_MIRROR=1 -> \\LUCTW\work\
MONOREPO_ROOT -> \\LUCTW\work\01\repo
```

## ② 口径校正（对 371-L 的一处措辞纠正）

- 371-L 把 `DCM_FORCE_MIRROR` 写成 work_root 的"镜像模式"，实测**该变量不参与 work_root 解析**（`work_root.py` 只读 `DCM_WORK`）；它的真实作用是让 verify_all 选镜像校验器。本轮按代码事实登记三种探针，避免把两个开关混为一谈。

## ③ 结论

- 三种解析路径均 rc=0：自动探测命中 work 根（含 06/07/08 + 00_*.md 标记）、`DCM_WORK` 显式优先、无 work 根时回退 monorepo 镜像。
- 376-B/376-C 改动未涉及路径解析，无回归；镜像目录内容滞后仍待 sync_monorepo（见 376-S）。
