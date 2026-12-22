# 任务346-K_work_root双模式回归复核v2（346-K · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 346-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

341-K 的滚动复核（v2）：重新复核 01 线脚本改为 `work_root.py` 自动探测后的双模式门禁结果（正常模式 / 镜像模式各实跑一次 verify_all，预期均 102/102）。重点确认**新脚本（本轮起不再有 D:\work 硬编码、无上溯推导回归）**的探测三优先级在两种模式下仍正确，无回归。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\work_root双模式复核_341K.md` —— 本卡 v1 母本（三优先级摘要 + 两模式实跑记录）。
2. `D:\work\01\repo\01\scripts\work_root.py` —— 探测实现（只读，核对三优先级：DCM_WORK 显式 / 自动探测 / None 回退镜像）。
3. `D:\work\01\repo\01\scripts\verify_all.py` —— 门禁入口（只读/复跑）。
4. `D:\work\01\repo\01\docs\verify_last.json` —— 最新基线（复跑后核对）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\work_root双模式复核_346K.md`（v2 滚动，母本 work_root双模式复核_341K.md）：
  1. work_root 三优先级摘要（DCM_WORK 显式 / monorepo 根上溯探测 / None 回退镜像）；
  2. 正常模式实跑记录（`python scripts/verify_all.py --daily --cache` → 102/102 rc=0）；
  3. 镜像模式实跑记录（`DCM_FORCE_MIRROR=1 python scripts/verify_all.py --daily --cache` → 102/102 rc=0，跑完恢复 DCM_FORCE_MIRROR 未设，并以正常模式最后复跑一次恢复正常基线）；
  4. 无上溯推导回归注记段——明确本轮新脚本不再存在 D:\work 硬编码、探测无上溯推导回归，两模式 VALIDATOR 落点正确（work 根 02/repo/tools/validate 与 monorepo 镜像 02/tools/validate）。
- [ ] `D:\work\01\repo\01\docs\TASK-346-K_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + `VERIFY_RC=0`（贴原始输出）。
2. `$env:DCM_FORCE_MIRROR='1'; python D:\work\01\repo\01\scripts\verify_all.py --daily --cache; Remove-Item Env:DCM_FORCE_MIRROR` → 尾部 `结果：102/102 通过` + rc=0；随后以正常模式复跑一次恢复基线（贴两段输出与恢复记录）。
3. 自证：贴 `work_root双模式复核_346K.md` 的两模式实跑记录段节选。

## 五、积分上限

≤ 240 积分（双模式实跑回归卡，实际按 30-50 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；本卡只复核不改造，不改任何 .py/.gd。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-346-K_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段，含镜像模式跑后基线恢复确认）。
