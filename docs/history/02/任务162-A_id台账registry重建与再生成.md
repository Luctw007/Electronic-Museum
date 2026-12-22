# 任务 162-A（02 线）：id 台账 registry.jsonl 重建与再生成方案 + rebuild 落地

> 适用账号：02 线。目标：`registry.jsonl` 因历史清理已为 0 字节（82-B 清空 + 现状 0 字节），
> 为它建立「可从 03/05 目录已用 id 再生成」的重建方案，并在 `id_registry.py` 落地 `rebuild`
> 子命令，使台账恢复为权威、后续 `allocate` 不再与目录既有 id 撞号。

## 一、适用

02 账号（管线线）。

## 二、前置引用（执行前必读）

- `D:\work\00_项目总览_需求与进度基线.md`（四·进度基线「目录/门禁」段 + 五-A，确认 registry.jsonl 已清空口径）
- `D:\work\02\repo\tools\index\id_registry.py`（现有 allocate / verify / --report 三命令；注意 allocate 续号目前**只扫台账**、不算目录已用 id）
- `D:\work\02\repo\docs\catalog\registry.jsonl`（当前 0 字节，本任务重建对象）
- `D:\work\02\repo\docs\TASK-123_完成报告.md`（审计结论：台账 0 条为 82-B 真实状态，非缺陷；A148/C504/E0/G401/M306/P203）
- `D:\work\02\repo\docs\TASK-82B_完成报告.md`（台账清空历史，明确「清空而非丢结构」）
- `D:\work\02\repo\tools\validate\catalog_ref_check.py`（REF-03 台账漂移语义：registry 分配 id 数 vs 目录实际使用数）
- `D:\work\02\repo\docs\内容包与目录规范_v0.6.md` §七（id 格式 `^[CGMPAEX]-[A-Z]{2,4}-\d{6}$` 与大类码对照表）
- 只读数据源：`D:\work\03\repo\docs\catalog\*.jsonl`、`D:\work\05\repo\docs\catalog\*.jsonl`（当前 1562 条 v2 已用 id 的真实来源，仅【读】）

## 三、交付物（`D:\work\02\repo\`）

1. `docs\id_registry_重建再生成方案.md`：方案文档，含——
   - 起因（82-B 清空 → 0 字节现状 → 空台账下 `allocate` 会从 `000001` 重发，与目录既有 id 撞号的风险）；
   - 重建口径（来源 = 03/05 目录文件已用**合法** id，同 id 首次出现为准，`source_file` 标注 `文件:行`，`batch` = 重建当日）；
   - 幂等与续号（重复执行不增重、不丢台账已有行；`allocate` 续号以「台账 ∪ 目录已用」的最大同前缀序号为起点）；
   - 与 REF-03 衔接（重建后 registry_count 应等于目录已用合法 id 数、allocated_unused 归 0）；
   - 交接说明（03/05 新增条目仍走 `allocate` 预留；已量产 22 台 id 不被重编号/改写——只读回填，不改目录文件）。
2. `tools\index\id_registry.py`：新增 `rebuild` 子命令（扫描给定目录 jsonl，去重回填 registry.jsonl，幂等）；
   并让 `allocate` 续号纳入目录已用 id（或以「rebuild 后台账为准」二者取一，须在方案中明确写定）。

## 四、验收（粘贴日志）

- 重建前：`python tools\index\id_registry.py --report --files <03/05 全部目录 jsonl>` 贴原文（应显示「台账 0 条 + 目录文件 N 个唯一 id」）；
- 重建：`python tools\index\id_registry.py rebuild <03/05 全部目录 jsonl>` 贴原文（应显示「回填 M 条、去重/非法跳过计数」）；
- 重建后：再跑 `--report` 贴原文（台账 M 条）；并 `python tools\validate\catalog_ref_check.py` 贴 REF-03 行（漂移应为 0）；
- 幂等：再跑一次 `rebuild`，应显示「已存在 / 无新增」，registry.jsonl 行数不变。

## 五、约束/红线

- 只修改 `D:\work\02\repo`；03/05 目录文件一律只读，不回写、不重编号任何既有 id；
- 重建出的台账只能是目录里**真实存在**的合法 id；遇非法/无前缀 id 一律跳过并计数报告，不得臆造；
- 不下载 ROM/二进制；本任务不涉史实，但仍不得编造任何数字/条目；
- 规范变更必须与存量内容包兼容：重建不改目录、不改键名、不改 id，22 台已量产包 0 影响；
- 禁止低质产出：方案须给可执行命令并对齐真实日志，禁止空泛「建议」或占位符数字。

## 六、预算

≤ 260 积分。

## 七、完成报告

`D:\work\02\repo\docs\TASK-162-A_完成报告.md`。