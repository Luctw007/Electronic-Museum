# 任务 336-I（01 线）：深度模型 gap 收口核对卡 v3（滚动 v2）

> 编号：TASK-336-I · 所属：01 工程线 · 本轮 01 线共 20 个子任务（336-A~336-T）。
> 背景：326-S v2 已复证八项 gap 静态面全部落地、326-H device_id 过滤零破坏、待实机项不变（#2 观感/#3 观感/#4 真跑联调/#6 材质/#8 性能）。本卡滚动到 v3：复核八项差距状态，确认静态面仍全落地、引擎侧零新增改动、待实机项不变。

## 1. 适用账号

01 执行账号（引擎）。只改 `D:\work\01\`。

## 2. 前置（执行前必须读，绝对路径）

1. `D:\work\01\repo\01\docs\深度模型gap收口核对卡_v2.md` —— 母本（v2 保留原文）。
2. `D:\work\01\repo\01\godot\scripts\explode_controller.gd` —— #2~#8 落地符号。
3. `D:\work\01\repo\01\godot\scripts\gateway_client.gd` —— 326-H `_handle_status` device_id 过滤。

## 3. 交付物（路径列表）

- [ ] `D:\work\01\repo\01\docs\深度模型gap收口核对卡_v3.md`（≥1200 字节，另存不覆盖 v2）：①八项差距逐条状态表刷新（各列：能力/状态/符号/说明；336 轮无引擎源码改动，八项与 v2 一致）；②结论（八项静态面仍全部已落地、待实机项不变）；③剩余 gap 任务指引（#3 相机插值本体/#4 真跑联调/#5 类码来源/#6 高亮材质，沿用 v1）+ v2→v3 变更说明。
- [ ] `D:\work\01\repo\01\docs\TASK-336-I_完成报告.md`。

> 边界：只核对不实机、不改 explode_controller.gd/gateway_client.gd；gap 状态以源码实际为准。

## 4. 验收（必须贴日志 + 退出码）

PowerShell 于 `D:\work\01\repo\01`：

1. `py -3.7 D:\work\01\repo\01\scripts\gd_symbol_check.py` → explode_controller/gateway_client 符号入池 + 汇总 `MISS 0` + `SYM_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\gd_naming_check.py` → `FAIL 0` + `NAM_RC=0`。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。

## 5. 红线

- 不下载/不启动 ROM、二进制、模拟器；不编造史实；gap 状态以 explode_controller.gd/gateway_client.gd 实际为准。
- 只改 01 线目录；禁止低质产出；完成报告 500–600 字（不含日志块）。
- 本任务不含任何 git/代理/PAT/推送条款（由统筹统一收口）。

## 6. 积分预算上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 7. 完成报告路径

`D:\work\01\repo\01\docs\TASK-336-I_完成报告.md`（含交付物清单、第 4 章每条命令原始日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明

本任务含全部执行上下文：账号、三份前置绝对路径、交付物与边界、三条验收命令（贴日志）、红线、积分、报告路径齐备。接棒新账号只读本文即可执行；若 gap 状态有变化以仓库实际为准并在「漂移」节回写。
