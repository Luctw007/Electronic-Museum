# 任务351-L_work_root双模式回归复核v3（351-L · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 351-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

346-K v2 的滚动（v3）：复核 work_root 双模式（正常共享盘模式 / DCM_FORCE_MIRROR 镜像模式）下 verify_all 均 102/102 无回归，确认无绝对路径残留。产出「work_root 双模式回归复核 v3」存证卡。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\work_root双模式复核_346K.md` —— 346-K v2 母本（两模式 102/102）。
2. `D:\work\01\repo\01\scripts\work_root.py` —— work_root 路径单一事实源（只读）。
3. `D:\work\01\repo\01\scripts\verify_all.py` —— 双模式回归入口（复跑）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\work_root双模式复核_351L.md`（v3 滚动，母本 346K）：
  1. 正常模式 verify_all 结果（102/102 或实际值）+ 镜像模式（DCM_FORCE_MIRROR=1）verify_all 结果，两模式均 rc=0；
  2. 无绝对路径残留核对（work_root.py 作为单一事实源，脚本均经 work_root 解析）；
  3. 双模式差异登记（若有则判是否有意设计）。
- [ ] `D:\work\01\repo\01\docs\TASK-351-L_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. 正常模式：`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + `VERIFY_RC=0`。
2. 镜像模式：`$env:DCM_FORCE_MIRROR='1'; python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + `VERIFY_RC=0`（贴两条输出与退出码）。
3. 自证：贴 `work_root双模式复核_351L.md` 双模式结果段节选。

## 五、积分上限

≤ 240 积分（双模式回归复核卡，实际按 30-50 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责，本线不做任何 git 操作；不改 work_root.py，两模式只复跑不擅改。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-351-L_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段）。
