# 任务 81-B（01 线 2/2）：01 线 git 仓库化（模板 + 各线照做指引）

> 适用账号：01 线。前置：用户采纳《项目建议_20261104》§六（git 化排入后续任务）。
> 目标：给 01 线 repo 建第一个版本库与忽略清单，并产出一页"各线照做"指引。

## 一、交付物（`D:\work\01\repo\`）

1. `git init` + 编写 `.gitignore`（`__pycache__/`、`*.pyc`、`third_party/`（整个目录）、
   `slots/_drill/`（假二进制演示件）、`demo_out/`、`docs/doctor_log_*.txt` 等临时产物）；
2. 首次提交（按 git 提交规范写 message，分阶段 add：代码 → 文档 → 内容树，避免大杂烩）；
3. `docs/git_workflow.md`：供 02/03/04/05 线照抄的操作卡（init/ignore 模板/每日一提交
   message 约定/禁入清单——**任何二进制与 ROM 一律不进版本库**，红线固化进 ignore）；
4. 贴 `git log --oneline` 首提交证据与 `git status` 干净输出。

## 二、验收

status 干净、ignore 命中验证（`git check-ignore third_party/mame/mame` 要有输出）、
红线条目明确。目标 ≤150 积分（只做 01 线与指引，不动他线目录）。

## 三、完成报告（`docs/TASK-81B_完成报告.md`，≤500 字）