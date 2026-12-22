# 任务 217-A（02 线）：id_registry source_file 回填修复（C-PC-000208，消除 CC-02 误报）

> 编号：TASK-217-A · 所属：02 管线线（id_registry/台账）· 与 217-B 并列为本轮两份子任务。
> 背景：213-A 跨线发现——`catalog_check` CC-02 报「C-PC-000208 与 id_registry 台账冲突」，根因是 202-A allocate 时 registry.jsonl 该 id 的 `source_file=null`（未回填来源文件），属 02 线 registry 回填缺陷。本任务回填 source_file（指向 Apple IIe 条目实际落盘的目录文件），消除 CC-02 误报。**只改 02 目录，纯登记回填，不改 03 线目录文件。**

## 1. 适用账号

02 线执行账号（规范/校验器/id_registry）。只改 `D:\work\02\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\02\repo\tools\id_registry.py` —— registry 工具（回填对象）。
2. `D:\work\02\repo\` 下 registry.jsonl —— C-PC-000208 条目现状（source_file=null）。
3. `D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl` —— Apple IIe 条目实际落盘位置（source_file 应指路径，只读）。
4. `D:\work\03\repo\docs\TASK-213-A_完成报告.md` —— CC-02 误报记录（只读）。
5. `D:\work\01\repo\01\scripts\catalog_check.py` 或 verify_all —— CC-02 复测口径。
6. `D:\work\01\repo\01\scripts\verify_all.py` —— 门禁只读复测。

## 3. 交付物（路径列表）

- [ ] **source_file 回填**：registry.jsonl 中 `C-PC-000208` 的 `source_file` 从 null 回填为实际来源文件（Apple IIe 条目所在目录文件路径），并以工具/脚本自证回填生效。
- [ ] **CC-02 误报消除自证**：复跑 catalog 相关检查，CC-02 对 C-PC-000208 的冲突报错消失（跨文件重复仍 0）。
- [ ] `D:\work\02\repo\docs\TASK-217-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不改 03 线目录文件（只回填 02 线 registry 台账）；不产包、不改校验器代码逻辑。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell：

1. 回填自证：贴 registry.jsonl C-PC-000208 条目回填前后 diff。
2. CC-02 复测：贴 catalog 相关检查输出（CC-02 无 C-PC-000208 冲突）。
3. 门禁只读复测（预期全 PASS、rc=0）：
   ```
   py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
4. 完成报告贴「与任务书的漂移」。

## 5. 红线

- **不下载**任何 ROM/二进制/介质；纯登记回填，零联网。
- **不臆造来源**：source_file 以 Apple IIe 条目实际落盘文件为准。
- **只改 02 目录**；不改 03 线目录文件、不改校验器代码逻辑。
- **禁低质产出**：回填有 diff、复测有日志；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\02\repo\docs\TASK-217-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 registry 结构与本文描述不一致，以 02 线仓库实际为准，并在完成报告「漂移」节回写。
