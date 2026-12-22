# 任务 186-A（01 线）：catalog 门禁修复 —— sync_monorepo 镜像「删同步」+ 清理通讯目录 v2 残留

> 编号：TASK-186-A · 所属：01 工程线（工具/门禁/镜像）· 与 186-B 并列为本轮两份子任务。
> 背景：`verify_all.py --daily --cache` 当前 **38/39 通过**，唯一 FAIL 是 `catalog`（rc=1、306 重复 id）。根因已定位：03 线在 163-A 已把活跃目录 `通讯与移动大类_目录_v2.jsonl` 归档（现在 `03\repo\docs\catalog\` 仅存「计算机 v2 + 通讯 v3」两文件，干净），但 `sync_monorepo.py` 的 `mirror_one()` 用 `robocopy /E` **只增不删**，导致 monorepo 镜像 `01\repo\03\docs\catalog\` 仍残留 `通讯与移动大类_目录_v2.jsonl` 与 `通讯与移动大类_目录_v2.md`，`catalog_ingest.py` 于是同时读到 v2 与 v3，报 306 条重复 id。本任务把镜像语义改为「源删除则镜像删除」并清理残留，让 catalog 门禁恢复全绿（40/40）。

## 1. 适用账号

01 执行账号（工具/门禁/镜像）。只改 `D:\work\01\` 目录；03/05 线文件只读不改。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\scripts\sync_monorepo.py` —— 待改（`mirror_one()` 的 robocopy 参数 `/E`）。
2. `D:\work\01\repo\03\docs\catalog\` —— 镜像残留现场（含 `通讯与移动大类_目录_v2.jsonl` + `_v2.md`，需清理）。
3. `D:\work\03\repo\docs\catalog\` —— 03 线活跃目录（仅「计算机 v2 + 通讯 v3」，删同步的唯一真相源，只读对照）。
4. `D:\work\01\repo\01\scripts\catalog_ingest.py` —— catalog 门禁实现（`--gate --gate-verify` 报重复 id 的源头）。
5. `D:\work\01\repo\01\scripts\verify_all.py` —— 门禁回归口径。
6. `D:\work\01\repo\01\scripts\sync_content.py` —— 只读参照（它只同步设备包到 godot/content，**不是**本次重复 id 的根因；别误改它）。
7. `D:\work\01\repo\01\docs\TASK-163-A_完成报告.md`（如存在）——「目录版本唯一治理」条款与 v2 归档动作复盘。

## 3. 交付物（路径列表）

- [ ] `D:\work\01\repo\01\scripts\sync_monorepo.py`（**改**）：`mirror_one()` 的 robocopy 参数由 `/E` 改为 **`/MIR`**（镜像语义，源删除→镜像删除）；若担心 `/MIR` 误删 monorepo 独有文件，改用 `/E /PURGE` 并保留 `/XD .git __pycache__ .workbuddy`、`/XF *.pyc`。改动后先在 `--dry-run` 下确认不会删除任何「仅存在于 monorepo、03/05 源目录没有」的合法文件（尤其 `01\repo\03\docs\TASK-*_完成报告.md` 是否与 03 源目录一致）。
- [ ] 清理镜像残留：删除 `D:\work\01\repo\03\docs\catalog\通讯与移动大类_目录_v2.jsonl` 与 `D:\work\01\repo\03\docs\catalog\通讯与移动大类_目录_v2.md`（03 活跃目录已归档，以 v3 为唯一真相源；**不得**动 `03\repo\docs\catalog\` 下的任何文件）。
- [ ] `D:\work\01\repo\01\docs\TASK-186-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不新增目录活跃版本、不改 catalog_ingest 的去重判定（重复 id 是「镜像残留」引起的假重复，不是判定逻辑错）；不改 `sync_content.py`；不动 03/05 线任何文件。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + `$LASTEXITCODE`）

PowerShell 于 `D:\work\01\repo`：

1. 清理前确认镜像残留存在（贴输出，作为根因证据）：
   ```
   Get-ChildItem .\03\docs\catalog\ -Filter "通讯与移动大类_目录_*.jsonl"
   ```
2. 清理残留（本任务改的是 monorepo 镜像，非 03 源目录）后，确认仅剩 v3：
   ```
   Remove-Item .\03\docs\catalog\通讯与移动大类_目录_v2.jsonl, .\03\docs\catalog\通讯与移动大类_目录_v2.md
   Get-ChildItem .\03\docs\catalog\ -Filter "通讯与移动大类_目录_*.jsonl"
   ```
3. catalog 门禁复测（预期 **错误 0**、跨文件重复 0、rc=0）：
   ```
   python .\01\scripts\verify_all.py --daily --cache
   ```
4. 镜像删同步自证（预期 rc≤7、日志无 `[FAIL]`；确认 `/MIR` 或 `/PURGE` 后镜像与源目录文件集合一致）：
   ```
   python .\01\scripts\sync_monorepo.py --dry-run
   python .\01\scripts\sync_monorepo.py
   ```

## 5. 红线

- **不下载**任何 ROM/二进制/介质；本任务纯文件/镜像语义修复，零联网、零二进制。
- **不误删**：清理只删 monorepo 镜像里已归档的通讯 v2 两个文件；`/MIR` 切换前必须 `--dry-run` 核对删除清单，确认无 monorepo 独有合法文件被误删。
- **只改 01 目录**（`scripts/sync_monorepo.py`、`01\repo\03\docs\catalog\` 镜像内残留清理、`docs/`）；03/05 线源目录只读不改。
- **禁低质产出**：脚本必须真实运行并贴日志；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 220 积分。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-186-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」（如实记录 `/MIR` vs `/E /PURGE` 的最终选择与 dry-run 核对结果、清理残留前后的 catalog 错误数、`verify_all` 计数变化，并按第 5 章红线处理）。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、七份前置文件绝对路径、交付物条目与明确的「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 robocopy 版本对 `/MIR`/`/PURGE` 行为与本文描述不一致，以实际 `--dry-run` 输出为准，并在完成报告「漂移」节回写。
