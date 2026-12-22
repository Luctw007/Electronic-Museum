# 任务 91-A（01 线 1/2）：CI 最小流水线 + main 分支保护

> 适用账号：01 线。前置：86-A（GitHub 已接，monorepo main 在推）。目标：让"提交即验证"
> 从人工变成机器——CI 跑 01 仓内可独立执行的步骤；并给 main 上保护。

## 一、交付物（`D:\work\01\repo\`）

1. `.github/workflows/ci_01.yml`：push/PR 到 main 时运行
   `py_compile 全仓 .py` + `scripts/m0_check.py` + `scripts/m1b_check.py` +
   `scripts/slot_consistency_check.py` + `scripts/gd_symbol_check.py`；
   注明 catalog/catalog_ref/pkg 步骤依赖 03/05 多仓暂不纳入 CI（放 README 注释说明）；
2. `docs/branch_protect.md`：main 分支保护设定步骤卡（网页操作，用户自行执行：
   Settings→Branches→Add rule→require PR before merging + require status checks）；
3. 推送 workflow 与文档（走 10808 代理 + 一次性令牌，规则照 86-A 铁律），
   贴 Actions 首次运行绿/红证据（若网络波动贴本地等价运行证据）。

## 二、验收

workflow 文件语法合法（actions 侧校验或本地 py_compile 全部步骤先行验证）；
branch_protect.md 一步步可照做。目标 ≤200 积分。

## 三、完成报告（`docs/TASK-91A_完成报告.md`，≤500 字）