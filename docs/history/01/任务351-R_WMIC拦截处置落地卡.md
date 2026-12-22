# 任务351-R_WMIC拦截处置落地卡（351-R · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 351-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

346-R 核查后的处置落地卡：基于 346-R 定位结论（`realrun_launch_check.py` 内部调用 WMIC.exe 被本机安全策略黑名单拦截，环境侧拦截非脚本失败），落地处置——若脚本内确无字面 WMIC 且拦截属环境侧，则维持注记不闭环并留待统筹放开策略；若确认存在可去除的 WMIC 依赖，则给出改脚本去 WMIC 的落地说明（改脚本须复跑 verify_all 复证）。本卡以处置落地说明为主，不擅自改安全策略。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\WMIC拦截注记核查_346R.md` —— 346-R 核查结论（调用落点定位 + 处置三条路径）。
2. `D:\work\01\repo\01\docs\TASK-346-R_完成报告.md` —— 346-R 落地结论（是否已补跑 / 是否维持拦截）。
3. `D:\work\01\repo\01\scripts\realrun_launch_check.py`、`launch_lib.py`、`emulator_doctor.py` —— 复核 WMIC 调用落点（只读，grep `WMIC`/`wmic`）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\WMIC拦截处置落地_351R.md`（新增）：
  1. 处置结论——二选一并注明：（a）脚本无字面 WMIC，拦截属环境侧，维持注记不闭环、留待统筹放开策略（推荐）；或（b）确认存在可去除 WMIC 依赖，给出改脚本去 WMIC 落地说明（若实施，改 `realrun_launch_check.py` 并复跑 verify_all 复证）；
  2. 同类依赖复查——launch_lib.py / emulator_doctor.py 是否存在同类黑名单风险调用，有则登记、无则注明；
  3. 处置后的注记滚动（拦截是否已解除、realrun_launch_check 是否已补跑）。
- [ ] `D:\work\01\repo\01\docs\TASK-351-R_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `Select-String -Path D:\work\01\repo\01\scripts\realrun_launch_check.py,launch_lib.py,emulator_doctor.py -Pattern 'WMIC|wmic'` → 贴命中行（有无字面 WMIC 佐证）。
2. `python D:\work\01\repo\01\scripts\realrun_launch_check.py --help` → 复现拦截或正常输出（贴原始输出，注明是否被安全策略拦截）。
3. 若改脚本去 WMIC：`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + `VERIFY_RC=0`。
4. 自证：贴 `WMIC拦截处置落地_351R.md` 处置结论段节选。

## 五、积分上限

≤ 240 积分（处置落地卡，实际按 30-50 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责，本线不做任何 git 操作；不擅自改安全策略（需统筹/用户侧环境配合）；若改脚本去 WMIC 须复跑 verify_all 复证。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-351-R_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段，含是否维持拦截不闭环 / 是否改脚本去 WMIC 的最终结论）。
