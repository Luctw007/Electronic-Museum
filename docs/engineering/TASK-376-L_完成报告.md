# TASK-376-L 完成报告

> 对应任务书：`01/任务376-L_work_root 双模式回归复核卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/work_root双模式复核_376L.md`（新增，1315 字节）
- [x] 本报告

## 二、执行过程

1. 读 `work_root.py` 确认解析序：`DCM_WORK` 环境变量 → 自动探测（monorepo 祖父目录是否含 06/07/08 与 00_*.md）→ 返回 None 走镜像回退。
2. 探针一（自动）：清空环境变量，`resolve_work_root()` 返回 `\\LUCTW\work\`，命中标记判定。
3. 探针二（显式）：`DCM_WORK=//LUCTW/work` 时返回 `//LUCTW/work`，证明显式优先于探测。
4. 探针三（校验器开关）：`DCM_FORCE_MIRROR=1` 时仍返回 `\\LUCTW\work\`，证明该变量不参与 work_root 解析，只影响 verify_all 选镜像校验器；顺带纠正 371-L 的措辞混淆。

## 三、验收结论

三条解析路径全部 rc=0、无回归；376-B/376-C 未触碰路径解析逻辑。对 371-L 一处措辞做了纠正——把 `DCM_FORCE_MIRROR` 当 work_root 的"镜像模式"不准确，两者是不同开关，本轮按代码事实登记，避免后续误用。

三探针的排序可直接写进部署说明：显式优先、自动兜底、镜像开关只影响校验器而不影响解析；顺序写清，才不会有人把 DCM_FORCE_MIRROR 当路径开关用。

## 四、自证

三次探针输出与 `MONOREPO_ROOT` 解析值均已贴出；文档 1315 字节 含三行探针表与口径校正小节。

## 五、遗留 / 未做

镜像目录内容滞后（未跑 sync_monorepo，收口由统筹执行）；「无 work 根时回退 monorepo 镜像」路径在本机无独立副本，只能做代码级核对，未做实际运行验证。另：自动探测要求父目录同时含 06/07/08 之一与 00_*.md，本机三项齐备，故判定不会误落到 monorepo 根。若 DCM_WORK 指向不存在路径，代码会忽略并回落自动探测，该分支已读码确认但未实跑。三探针均无异常退出。

## 六、与任务书的漂移与红线

任务书写「两模式各跑一次」，实际跑三探针（多出 DCM_FORCE_MIRROR 一支），属加强；另纠正母本措辞一处，已回写。红线：只读脚本、未改 work_root.py；无环境变量残留（跑完即清）。

## 验收日志

命令：work_root 三探针

```
正常模式 resolve_work_root -> \LUCTW\workDCM_WORK 显式模式 -> //LUCTW/work
DCM_FORCE_MIRROR=1 -> \LUCTW\workMONOREPO_ROOT -> \LUCTW\work
epo
```
