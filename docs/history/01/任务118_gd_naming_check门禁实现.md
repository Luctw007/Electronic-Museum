# 任务 118（01 线）：gd_naming_check 门禁实现

> 编号：TASK-118 · 所属：01 工程线（引擎/网关/门禁/工具链）· 执行账号：新账号 A
> 需求来源：02 线《规范增补 v0.6.3》附录 A（只定义、不实现，由 01 线落地工具）。

## 适用

01 执行账号（"新账号 A"）。实现 `gd_naming_check.py` 静态门禁并挂入门禁链，与 `gd_symbol_check.py` 并列。

## 前置

- `D:\work\02\repo\docs\规范增补_v0.6.3.md` 附录 A：GN-01/02/03 检查点与输出格式的权威需求描述。
- `01/scripts/gd_symbol_check.py`：输出格式同款（逐条 `[OK/MISS]` + 末尾汇总 + 退出码约定）。
- `01/scripts/verify_all.py`：`gd_step`（`scripts/gd_symbol_check.py`）挂接点，本任务要并入 `gd_naming_check.py`。
- `01/docs/defects/DEFECT-RUN-01.md`：`get_index/get_meta` 与原生方法冲突的真实反例。

## 交付物

- [ ] `01/scripts/gd_naming_check.py`（新增）：静态文本扫描 `01/godot/scripts/*.gd`，实现——
  - GN-01：`func <name>(` 的 `<name>` 命中 Object/Node 原生方法黑名单（`get_meta/get_index/get_name/get_parent/get_class/get_path/get_child/get_node/set_meta/set_name/has_method` 等）→ `FAIL GN-01 <文件>:<行> 方法名 <name> 与原生冲突`；
  - GN-02：`var <id> := ...`（三元/动态调用）且左侧未显式标注类型 → `FAIL GN-02 <文件>:<行> := 推断 Variant 未标注类型`；
  - GN-03：类型标注 `<Type>` 未在工程任何 gd 声明 `class_name <Type>` → `FAIL GN-03 <文件>:<行> 类型 <Type> 未注册 class_name`；
  - 末尾 `FAIL n` 计数行；全过退出码 0，有 FAIL 退出码 1。
- [ ] `01/scripts/verify_all.py`（改）：把 `gd_naming_check.py` 并入 `gd` 步（紧跟 `gd_symbol_check.py`）。
- [ ] `01/docs/TASK-118_完成报告.md`。

## 验收

1. 粘贴 `python 01/scripts/gd_naming_check.py` 输出，末尾须为 `FAIL 0`、退出码 0。
2. 粘贴 `python 01/scripts/verify_all.py --daily` 末尾汇总，须仍全通过（`gd` 步含新检查）。

## 约束 / 红线

- 只修改 `01/godot/` 与 `01/scripts/`；02 线规范的实现边界按其附录 A 描述执行，不回头改 02 线文件。
- 不做 git 操作、代理或推送；永不下载 ROM/二进制。
- 仅静态文本匹配、不解析 GDScript 语义；误报加白名单（如注释/局部变量名），不改被测脚本语义。

## 预算

150–300 积分，建议 280。

## 完成报告

写至 `01/docs/TASK-118_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。