# WMIC 拦截注记核查 346R（docs/WMIC拦截注记核查_346R.md · TASK-346-R）

> TASK-346-R 交付。核查 341-T 环境注记：定位 realrun_launch_check.py 内部触发 WMIC.exe 黑名单拦截的根因与落点，给出处置说明。

## ① WMIC 调用落点定位

- `grep -niE "WMIC|wmic" scripts/realrun_launch_check.py` → **0 命中**；import 仅 `os / subprocess / sys`。
- 脚本结构：`main()` 经 subprocess 串行拉起 `launch_device.py --dry-run`、`python -m gw.emulators.<mod> --check-binary`、`emulator_doctor.py`（后者再跑 gateway self-test + 二进制 -version 探测）。
- 结论：**脚本无字面 WMIC 调用**，WMIC.exe 尝试启动来自子进程链的间接触发（Windows 下进程/系统信息探测），非脚本显式 `wmic` 命令。

## ② 拦截性质判定

- 环境侧安全策略黑名单拦截（非脚本逻辑失败），与 341-R/341-T 登记一致；脚本主流程各组件（launch_device dry-run、emulator_doctor）均 rc=0 复跑通过。

## ③ 处置说明（三条可选路径）

- **（a）放开安全策略后补跑（推荐）**：需统筹/用户侧在 Security Center 移除 WMIC.exe 黑名单后补跑 realrun_launch_check.py，三台×3 步全 PASS 复证；
- **（b）改脚本去 WMIC 依赖**：脚本本无字面 wmic，需定位间接触发源（子进程链），若实施需跑 verify_all 复证；
- **（c）维持拦截、后续注记不闭环**：本线不擅自改安全策略/脚本，在后续任务继续注记。

## ④ 同类依赖核查

- `grep -niE "WMIC|wmic" scripts/launch_lib.py scripts/emulator_doctor.py` → **0 命中**，无同类字面 WMIC 依赖（emulator_doctor 尾部亦见 WMIC 拦截，同为间接触发）。
