# 任务 123（02 线）：id_registry 全量审计（跨线唯一性月度审计报告）

> 适用账号：02 线。目标：对 id_registry 台账 + 03/05 线目录做全量唯一性审计，产出本月度审计报告，
> 确保万级目录的 id 全局不重、可追溯。

## 一、适用

02 账号（管线线）。

## 二、前置引用

- `D:\work\02\repo\tools\index\id_registry.py`（verify / --report 三命令）
- `D:\work\02\repo\docs\catalog\registry.jsonl`（分配台账，82-B 已清空至 0 条）
- 目录数据：`D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl`、`通讯与移动大类_目录_v2.jsonl`、
  `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`、`游戏机与手持大类_目录_v2.jsonl`
  （及其 v1 旧版）
- `D:\work\02\repo\docs\内容包与目录规范_v0.6.md` §七 大类码对照表（id 格式 `^[CGMPAEX]-[A-Z]{2,4}-\d{6}$`）
- `D:\work\02\repo\tools\validate\catalog_check.py`（CC-02 id 唯一性+格式）

## 三、交付物（`D:\work\02\repo\`）

1. `docs/id_registry_月度审计_<YYYY-MM>.md`：月度审计报告，含——
   - verify 结果：跨文件重复 id / 格式错 / 越界（序号为 0）逐项计数 + 样例；
   - --report 大类码使用统计（C/G/M/A/P/E/X 各计数）；
   - 03 线无前缀 slug id（待迁移至 C-/M- 前缀）清单与条数；
   - 台账漂移核对（registry 已分配 id 数 vs 目录实际使用数，与 catalog_ref_check REF-03 口径对齐）；
   - 结论：本月是否全绿、待修清单（分属哪条线）。

## 四、验收（粘贴日志/证据）

- `python tools/index/id_registry.py verify <目录文件...>` 实跑日志原文（重复/格式错/越界计数）；
- `python tools/index/id_registry.py --report --files <目录文件...>` 实跑输出；
- 报告页面粘贴的计数与实际日志一致，跨线重复 id 若 >0 必须逐条列出样例 id + 两个出现位置。

## 五、约束/红线

- 只修改 `D:\work\02\repo`；仅【读】03/05 目录文件与 01 侧无关文件，不改 01/03/04/05 任何文件；
- 审计结论必须来自工具实跑输出，不得编造数字；台账为空（0 条）是 82-B 真实状态，须如实体现。

## 六、预算

200 积分。

## 七、完成报告

`docs/TASK-123_完成报告.md`（≤500 字）。