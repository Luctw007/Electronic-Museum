# 任务 207-B（02 线）：cray-1 新包过闸实测 + 第二批分档口径补记（supercomputer 新 category）

> 编号：TASK-207-B · 所属：02 管线线（校验器/分档口径）· 与 207-A 并列为本轮两份子任务。
> 背景：203-A 已产 cray-1 包（category=supercomputer，第二批首个超级计算机 category 包，78 PASS 已过闸）。202-B 复跑时 cray-1 尚未反链（REF-02 缺失 1）；现 203-A 已补反链（C-SC-000003 done）。本任务对 cray-1 做**过闸实测复跑**（validate/model_check/catalog_ref 全链），并把「supercomputer 新 category 过闸」补记进第二批分档口径。**只改 02 目录，纯校验复跑 + 口径补记，不改 03 线文件。**

## 1. 适用账号

02 线执行账号（规范/校验器）。只改 `D:\work\02\` 目录。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\02\repo\tools\validate\validate.py` + `model_check.py` —— 过闸校验器（执行对象）。
2. `D:\work\03\repo\content\cray-1\` —— 新包（复跑对象，只读）。
3. `D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl` —— 反链状态（只读核对：C-SC-000003 done）。
4. `D:\work\01\repo\01\scripts\catalog_ref_ci.py` —— 反链门禁（复跑对象）。
5. `D:\work\02\repo\docs\第二批分档验收口径_v1.md` —— 分档口径母本（补记对象）。
6. `D:\work\02\repo\docs\镜像收口口径_v1.md` —— 202-B 产物（待镜像清单现状）。

## 3. 交付物（路径列表）

- [ ] **cray-1 过闸实测复跑**：validate（预期 78 PASS/0 FAIL）+ model_check（MR 全过）+ catalog_ref（REF-01~04 全 0，确认 cray-1 反链已补齐、无残留 FAIL），贴日志。
- [ ] **分档口径补记**：`D:\work\02\repo\docs\第二批分档验收口径_v1.md` 补「supercomputer category 过闸记录」：cray-1 为第二批首个 `category=supercomputer` 包，validate 枚举放行、S 档「无 bone → emulator=none」口径适用、目录 taxonomy「计算机/超级计算机/向量机」对齐结论。
- [ ] `D:\work\02\repo\docs\TASK-207-B_完成报告.md`（见第 7 章）。

> 边界（本任务不做的）：不镜像、不改 03 线文件、不产包、不改校验器代码逻辑；只复跑 + 口径补记。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出 + 退出码）

PowerShell：

1. cray-1 validate/model_check/catalog_ref 复跑日志（贴输出与退出码）。
2. 分档口径补记自证：贴补记节原文。
3. 门禁只读复测（预期全 PASS、rc=0）：
   ```
   py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
4. 完成报告贴「与任务书的漂移」（实测 FAIL 数、cray-1 反链状态）。

## 5. 红线

- **不下载**任何 ROM/二进制/介质；纯校验复跑，零联网。
- **不臆造结果**：复跑 FAIL 如实记录；口径补记以实测 + 研究卡为依据。
- **只改 02 目录**；不改 03 线内容包/目录 jsonl（只读复跑）。
- **禁低质产出**：复跑有日志、口径有依据；完成报告 500–600 字（不含日志块）。
- 本任务**不含任何 git/代理/PAT/推送条款**（由统筹统一收口）。

## 6. 积分预算上限

≤ 200 积分。

## 7. 完成报告路径

写至 `D:\work\02\repo\docs\TASK-207-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每条命令的原始日志与退出码、以及「与任务书的漂移」。

## 8. 自包含说明

本任务已含全部执行所需上下文：适用账号、六份前置文件绝对路径、交付物条目与「本任务不做」边界、四条验收命令（含贴日志要求）、红线、积分预算、报告路径齐备。接棒新账号只读本文即可执行；若复跑结果与本文预期不一致，以实测为准，并在完成报告「漂移」节回写。
