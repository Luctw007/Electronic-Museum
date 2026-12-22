# 任务346-R_WMIC拦截注记核查卡（346-R · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 346-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

核查 341-T 提及的环境注记：定位 `realrun_launch_check.py` 内部调用 WMIC.exe 被本机安全策略黑名单拦截的根因与落点，给出处置说明（环境侧拦截非脚本失败；是否可在放开策略后补跑，或改脚本避免 WMIC 依赖）。本卡定位与处置说明为主，不擅自改脚本/改安全策略。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\TASK-341-R_完成报告.md` —— 341-R 漂移节「realrun_launch_check.py 因 WMIC.exe 黑名单拦截未能复跑」原文。
2. `D:\work\01\repo\01\docs\341轮总览.md` —— 341 轮遗留「WMIC 拦截」注记原文。
3. `D:\work\01\repo\01\scripts\realrun_launch_check.py` —— 定位 WMIC 调用落点（只读，grep `WMIC` / `wmic`）。
4. `D:\work\01\repo\01\scripts\launch_lib.py`、`emulator_doctor.py` —— 是否存在同类 WMIC 依赖（只读核对）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\WMIC拦截注记核查_346R.md`（新增）：
  1. WMIC 调用落点定位——`realrun_launch_check.py` 中调用 WMIC.exe 的确切行/函数与用途（grep 结果转录）；
  2. 拦截性质判定——环境侧安全策略黑名单拦截（非脚本逻辑失败），与 341-R/341-T 登记一致；
  3. 处置说明——给出三条可选路径并标注推荐：（a）放开该安全策略后补跑（推荐，需统筹/用户侧环境配合）；（b）改脚本去掉 WMIC 依赖（改用纯 stdlib / 其它探测方式，若实施则需跑 verify_all 复证）；（c）维持拦截、在后续任务继续注记不闭环；
  4. 同类依赖核查——launch_lib.py / emulator_doctor.py 是否也存在 WMIC 或同类黑名单风险调用，有则登记、无则注明。
- [ ] `D:\work\01\repo\01\docs\TASK-346-R_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\realrun_launch_check.py --help` → 复现 WMIC 拦截（贴原始输出/错误，注明被安全策略拦截）或已放开则贴正常输出。
2. grep 证据：贴 `realrun_launch_check.py` 中 `WMIC`/`wmic` 命中行（`Select-String -Path ... -Pattern 'WMIC|wmic'`）。
3. 自证：贴 `WMIC拦截注记核查_346R.md` 的调用落点定位段 + 处置说明段节选。

## 五、积分上限

≤ 240 积分（定位+处置说明卡，实际按 30-50 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；本卡以定位与处置说明为主，不擅自修改安全策略、不擅自改脚本（若确需改脚本去 WMIC，须在处置说明写明依据并复跑 verify_all 复证）。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-346-R_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段，含是否已补跑/是否维持拦截不闭环的结论）。
