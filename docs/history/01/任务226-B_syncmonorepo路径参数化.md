# 任务 226-B（01 线）：sync_monorepo.py 路径参数化（支持非 D:\work 环境，dry-run 验证）

> 编号：TASK-226-B · 所属：01 工程线（工具链/镜像）· 与 226-A 并列为本轮两份子任务。
> 背景：镜像收口连续多轮受阻——`sync_monorepo.py` 硬编码 `D:\work` 源路径，统筹在无 D: 盘符映射的环境（UNC 直连共享盘）无法执行镜像，hp-2100 镜像 stale 因此持续致 hard 门禁 40/41 误报。本任务把脚本**路径参数化**：支持 `DCM_WORK` 环境变量（优先）→ 回退 `D:\work`，并 dry-run 验证不落盘。**只改 01 目录，纯脚本改造，不执行真实镜像（dry-run 仅 /L 列表）。**

## 1. 适用账号

01 执行账号（工具链/镜像）。只改 `D:\work\01\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\scripts\sync_monorepo.py` —— 镜像脚本（改造对象，L25 硬编码 `D:\work`）。
2. `D:\work\01\repo\01\scripts\sync_content.py` —— 同族脚本（若同有硬编码一并参数化，以实际为准）。
3. `D:\work\02\repo\docs\镜像收口口径_v2.md` —— 222-B 产物（待镜像 12 台 + 收口步骤，只读）。
4. `D:\work\01\repo\01\docs\镜像收口预检_v1.md` —— 211-B 产物（差异清单，只读）。
5. `D:\work\01\repo\01\scripts\verify_all.py` + `release_check.py` —— 回归口径。

## 3. 交付物（路径列表）

- [ ] **路径参数化**：`D:\work\01\repo\01\scripts\sync_monorepo.py` 源根从硬编码 `r"D:\work"` 改为 `os.environ.get("DCM_WORK", r"D:\work")`（环境变量优先，回退保持既有行为）；docstring 补用法说明（UNC 环境下 `$env:DCM_WORK="\\...\work"; py -3.7 ...\sync_monorepo.py --dry-run`）。
- [ ] **dry-run 验证**：`--dry-run` 模式实测（/L 列表模式不落盘），贴四线镜像计划输出（源/目标路径 + 将复制/删除文件数，rc≤7 为成功）。
- [ ] `D:\work\01\repo\01\docs\TASK-226-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：**不执行真实镜像**（dry-run 仅列表；真实 sync 由统筹在收口时执行）；不执行 git/推送；不改 02/03/05 线。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell 于 `D:\work\01\repo`：

1. hard 门禁回归（如实记录；镜像 hp-2100 stale FAIL 则按 81-A 降级复跑贴两种口径）：
   ```
   py -3.7 .\01\scripts\verify_all.py --daily --cache
   ```
2. dry-run 验证（设置 DCM_WORK 指向共享盘 UNC 路径后跑 dry-run，贴输出与 rc）：
   ```
   $env:DCM_WORK="\\DESKTOP-2IDAL09\work"; py -3.7 .\01\scripts\sync_monorepo.py --dry-run
   ```
3. 回退兼容自证：不设 DCM_WORK 时仍回退 `D:\work`（贴源码行或运行提示）。
4. `release_check.py` 回归（预期 `硬断言 FAIL 0 处`、rc=0）。

## 5. 红线

- **不执行真实镜像 / 不执行 git**（dry-run 仅 /L 列表；真实收口由统筹统一做）。
- **不下载 / 不启动**任何二进制、模拟器进程。
- **只改 01 目录**；不改 02/03/05 线。
- **禁低质产出**：改造有 diff、dry-run 有输出、回退兼容有自证；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-226-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、五份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若脚本结构与本文描述不一致，以仓库实际为准，并在完成报告「漂移」节回写。
