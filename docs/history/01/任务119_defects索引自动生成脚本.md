# 任务 119（01 线）：defects 索引自动生成脚本

> 编号：TASK-119 · 所属：01 工程线（引擎/网关/门禁/工具链）· 执行账号：新账号 A

## 适用

01 执行账号（"新账号 A"）。写一个脚本扫描缺陷文档，自动生成 defects 索引，避免手工维护遗漏。

## 前置

- `01/docs/defects/DEFECT-RUN-01.md` ~ `DEFECT-RUN-07.md`：7 条实机首验缺陷（状态行均含 `closed`），标题/现象/修复/复盘结构一致。
- `01/scripts/gen_exhibit_index.py`：生成器体例（`--dry-run/--verify`、末尾总结行）参照。
- `01/docs/PROJECT_STATS.md`、`01/docs/verify_last.json`：可选趋势口径。

## 交付物

- [ ] `01/scripts/gen_defects_index.py`（新增）：扫描 `01/docs/defects/DEFECT-RUN-*.md`，提取标题、状态（closed/open）、修复提交行、关联任务，生成索引表格（open/closed 计数）。
- [ ] `01/docs/defects/index.md`：脚本生成产物（非手工编辑）。
- [ ] `01/docs/TASK-119_完成报告.md`。

## 验收

1. 粘贴 `python 01/scripts/gen_defects_index.py` 输出（7 条、closed 7 / open 0）。
2. 粘贴生成的 `01/docs/defects/index.md` 首表片段作为证据。

## 约束 / 红线

- 代码只修改 `01/scripts/`（脚本）与 `01/docs/`（生成产物）；不改缺陷原始文档内容。
- 不做 git 操作、代理或推送；永不下载 ROM/二进制。
- 脚本须纯文本解析、对缺字段可降级（缺状态按 `open` 标记但不崩溃），遵循现有生成器风格。

## 预算

150–300 积分，建议 210。

## 完成报告

写至 `01/docs/TASK-119_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。