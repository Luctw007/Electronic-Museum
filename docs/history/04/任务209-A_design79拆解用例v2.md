# 任务 209-A（04 线）：design 79 拆解体验验收用例更新（第二批新包 6 件基线）

> 编号：209-A（04 线·本轮编号 209 的 A 任务，与 209-B 同批配套）
> 性质：73 号《拆解体验深化规格》已出；第二批新包（UNIVAC I / CDC 6600 / Cray-1 / Amiga 1000 等）均为 assemblies 6 件基线。本任务把 58 号《拆解体验验收用例》更新为覆盖第二批新包的 **v2**，衔接 73 号 L0→L1→L2→L3 层级与「无 assemblies 显待产」口径。**纯文档，不写代码、不改内容包。**

## 1. 适用账号

04 线体验账号（交互/UI/测试）。

## 2. 前置（执行前必读，绝对路径）

- 拆解用例母本（更新对象）：`D:\work\04\repo\docs\design\58_拆解体验验收用例.md`
- 拆解规格（层级/交互口径）：`D:\work\04\repo\docs\design\73_拆解体验深化规格.md`、`D:\work\04\repo\docs\design\32_拆解深度体验规格.md`
- 第二批新包 6 件基线（用例对象）：`D:\work\03\repo\content\univac-1\assemblies\MESHES.md`、`D:\work\03\repo\content\cdc-6600\assemblies\MESHES.md`、`D:\work\03\repo\content\cray-1\assemblies\MESHES.md`（只读）
- 用例编号台账：`D:\work\04\repo\docs\design\47_四厅用例总表.md`
- 门禁只读复测：`D:\work\01\repo\01\scripts\verify_all.py`

## 3. 交付物（路径）

1. `D:\work\04\repo\docs\design\79_拆解体验验收用例_v2.md`（去空白 ≥2500 字节）：第二批新包 6 件基线的拆解用例（L0 整机→L1 部件→L2 子件→L3 role ≤3 判据）+ 与 58 号 v1 的差异表 + 用例编号续 47 号台账不跳号。
2. `D:\work\04\repo\docs\design\TASK-209-A_完成报告.md`（见第 7 章）。

## 4. 验收（必须贴日志）

1. 文件字节数自检（去空白 ≥2500），贴字节数。
2. 关键字自检：`Select-String` 命中「L0」「L1」「L2」「L3」「6 件」等，贴命中行。
3. 门禁只读复测：`py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出。
4. 完成报告贴「与任务书的漂移」。

## 5. 红线

- 不下载任何 ROM/二进制/介质；纯文档，零联网。
- 不编造史实（本任务不引入设备史实断言）。
- 只改 04 目录（`docs\design\`），不碰 01/02/03/05 线。
- 不写代码、不改内容包/装配体/图鉴短卡。
- 禁低质产出：用例判据可执行、编号不跳号；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算

≤ 240 积分。

## 7. 完成报告路径

`D:\work\04\repo\docs\design\TASK-209-A_完成报告.md`（贴第 4 章全部日志）。

## 8. 自包含

接棒账号只读本文档即可执行；本任务不含 git 操作（推送由统筹统一收口）。
