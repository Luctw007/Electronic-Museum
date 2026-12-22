# WMIC 拦截处置落地 351R（docs/WMIC拦截处置落地_351R.md · TASK-351-R）

> TASK-351-R 交付。基于 346-R 核查定位结论，落地处置。本卡以处置落地说明为主，不擅自改安全策略。

## ① 处置结论

- **选（a）维持注记不闭环、留待统筹放开策略（推荐）**：脚本 `realrun_launch_check.py` 无字面 `wmic`/`WMIC` 引用（grep 0 命中，import 仅 os/subprocess/sys），拦截属环境侧安全策略黑名单（子进程链间接触发），非脚本逻辑失败——故不改脚本，维持注记不闭环，留待统筹/用户侧在 Security Center 放开 WMIC.exe 黑名单后补跑。

## ② 同类依赖复查

- `grep -niE "WMIC|wmic" scripts/launch_lib.py scripts/emulator_doctor.py` → **0 命中**，无同类字面 WMIC 依赖（emulator_doctor 尾部亦见 WMIC 拦截，同为间接触发）。

## ③ 处置后的注记滚动

- 拦截未解除、realrun_launch_check.py 未补跑（维持拦截不闭环）；三台决策链干跑（launch_device --dry-run）均 rc=0 正常，不受影响。

## ④ 结论

- 维持注记不闭环；不擅改安全策略、不擅改脚本；若后续需去 WMIC，另立卡（改脚本须复跑 verify_all 复证）。
