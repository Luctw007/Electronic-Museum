# 任务 202-A（02 线）：Apple IIe 目录 id allocate 正式分配

> 编号：TASK-202-A · 所属：02 管线线（id_registry/目录治理）· 与 202-B 并列为本轮两份子任务。
> 背景：197-A 已在 `1x待办清单_v1.md` 登记「Apple IIe（第二批第 8 台）目录 id `C-PC-0000xx` 待 allocate」。198-B 已产 Apple IIe 单独研究卡（`hall-personal-batch2\11_AppleIIe.md`，证据 S116–S118）。本任务由 02 线 **id_registry allocate 分配 Apple IIe 真实 id** 并登记，为 03/05 线后续产包回填做准备。**只改 02 目录；不产包、不改目录 jsonl（目录条目由 03 线产包时回填）。**

## 1. 适用账号

02 线执行账号（规范/校验器/id_registry）。只改 `D:\work\02\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\02\repo\tools\id_registry.py` —— allocate 工具（本任务执行对象）。
2. `D:\work\02\repo\docs\1x待办清单_v1.md` —— §六 目录侧待办（Apple IIe 登记母本，本任务销账）。
3. `D:\work\03\repo\docs\catalog\第二批定案表_v2_草案.md` —— 第 8 台 Apple IIe 占位 `C-PC-0000xx` 说明（只读）。
4. `D:\work\03\repo\docs\research\hall-personal-batch2\11_AppleIIe.md` —— 198-B 研究卡（allocate 依据，只读）。
5. `D:\work\02\repo\docs\id_registry_月度审计_2026-11.md` —— id 登记现状与审计口径。
6. `D:\work\01\repo\01\scripts\verify_all.py` —— 门禁只读复测。

## 3. 交付物（路径列表）

- [ ] **Apple IIe id allocate**：用 `id_registry` 为 Apple IIe 分配真实目录 id（计算机/个人机类，`allocate` 具体命令以工具用法为准，参照既有 Apple II 系条目），输出新 id（预期 `C-PC-xxxxxx` 连续号）并登记到 id_registry 台账。
- [ ] **待办销账**：`D:\work\02\repo\docs\1x待办清单_v1.md` §六 Apple IIe 条目状态更新为「id 已分配：`<新id>`（202-A）」，注明「03/05 线产包时回填目录条目」。
- [ ] **回填指引**：在待办清单（或单独登记行）写明 Apple IIe 产包时的目录回填字段（status=done、device_id=apple-iie、research_doc=hall-personal-batch2/11_AppleIIe.md），供 03/05 线领用。
- [ ] `D:\work\02\repo\docs\TASK-202-A_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不改 03 线目录 jsonl（回填由产包线做）；不产包；不代 01 线改门禁；不改 01/03/04/05 线文件。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell：

1. allocate 执行日志：贴 `id_registry` allocate 命令与输出（新 id + 登记结果）。
2. 待办销账自证：贴 `1x待办清单_v1.md` §六 更新后条目原文。
3. 门禁只读复测（预期全 PASS、rc=0）：
   ```
   py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
4. 完成报告贴「与任务书的漂移」（新 id 实际值、与既有 Apple II 系条目无冲突自证）。

## 5. 红线

- **不下载**任何 ROM/二进制/介质；纯登记操作，零联网。
- **不编造史实 / 不臆造 id**：allocate 以工具为准，新 id 与既有条目不冲突（自证无重复）。
- **只改 02 目录**；不改 03 线目录 jsonl（只登记 + 指引）。
- **禁低质产出**：allocate 有日志、销账有原文；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\02\repo\docs\TASK-202-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若 id_registry 用法与本描述不一致，以工具 help 为准，并在完成报告「漂移」节回写。
