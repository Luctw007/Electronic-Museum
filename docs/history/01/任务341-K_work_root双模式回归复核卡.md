# 任务341-K_work_root双模式回归复核卡（341-K · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 341-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

复核 01 线脚本从 `D:\work` 硬编码改为 `work_root.py` 自动探测（DCM_WORK 环境变量 → 自动探测 → monorepo 镜像回退）后的双模式门禁结果：正常模式与镜像模式各实跑一次 `verify_all.py --daily --cache`，预期均为 102/102。本卡只复核不改造。

## 二、前置（先读）

1. `D:\work\01\repo\01\scripts\work_root.py` —— 解析优先级与回退契约（只读，全文 46 行）。
2. `D:\work\01\repo\01\docs\TASK-226-B_完成报告.md` —— DCM_WORK 参数化改造说明。
3. `D:\work\01\repo\01\docs\TASK-96B_完成报告.md` —— 镜像回退改造说明。
4. `D:\work\01\repo\01\scripts\verify_all.py` —— VALIDATOR 与 catalog_ref 镜像回退落点（只读 L34-42/L114-123）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\work_root双模式复核_341K.md`（新增 ≥1200 字节）：
  1. work_root 三优先级摘要——①`DCM_WORK` 环境变量显式指定；②自动探测（monorepo 根上溯，同时含 06/07/08 线目录之一与 `00_*.md` 交接文档才认定）；③都不可得返回 None → 调用方回退 monorepo 镜像；
  2. 正常模式实跑记录（贴 `结果：102/102 通过` 行 + rc=0）；
  3. 镜像模式实跑记录（`$env:DCM_FORCE_MIRROR='1'` 后贴 `结果：102/102 通过` 行 + rc=0；跑完恢复 `$env:DCM_FORCE_MIRROR=$null`）；
  4. 结论（两模式一致、无回归；只复核不改造，未改任何 .py/.gd）；
  5. 注意项（镜像模式跑完后 `docs/verify_last.json` 为镜像模式结果；如需保持正常模式基线，最后再以正常模式复跑一次并注明）。
- [ ] `D:\work\01\repo\01\docs\TASK-341-K_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. 正常模式：`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + rc=0（贴尾部）。
2. 镜像模式：`$env:DCM_FORCE_MIRROR='1'; python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + rc=0（贴尾部）；随后 `$env:DCM_FORCE_MIRROR=$null`。
3. 自证：贴两次「结果：x/x」行并排对照 + 复核 md 字节数（>1200）；报告注明未改任何 .py。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；01 线任务书不含任何 git 条款。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-341-K_完成报告.md`（500-600 字；必须贴第 四 节每条命令原始日志与退出码；必须写「遗留/未做」段）。
