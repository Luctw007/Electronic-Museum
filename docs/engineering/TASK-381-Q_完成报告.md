# TASK-381-Q_完成报告（WMIC 拦截处置落地卡）

> 01 工程线 TASK-381-Q 交付。完成日期：2026-12-10。正文字数（不含验收日志）：504。

## 一、任务与口径

维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑 `realrun_launch_check`，交付 `docs/WMIC拦截处置落地_381Q.md`。口径：不绕策略、不改探测方式规避；凡"拦截造成的证据缺口"必须显式登记，不得用降级输出冒充真跑证据。

## 二、执行动作

1. 取母本：任务卡写 `WMIC拦截处置落地_376Q.md`，实际为 `docs/WMIC拦截处置落地_376R.md`（1776 字节），按实际文件取用并回写偏差。
2. 全仓扫 WMIC 字面：`grep -rn "wmic\|WMIC" scripts gw` 得 1 命中，核对为 381-S 新增注释、非调用点。
3. 跑 doctor（93s），记录末尾策略提示原文与 14 项汇总。
4. 尝试 `realrun_launch_check.py --help`，被同一策略拦截，作为"真跑取证受阻"的新证据。
5. 写影响面对照表（体检 / mame 探测 / 提示 / 真跑）与三条处置路径。

## 三、结论与实测

脚本无 WMIC 调用（唯一命中为注释）；拦截提示仍在；mame `-version` 经 381-S 阈值调整后可读 `0.289`，假阴性消除；`realrun_launch_check` 尝试即被拦截。判定标准是"脚本无 WMIC 调用即视为 01 线不可自修"，只能等策略放开，故维持注记不是消极。影响面从"杀进程树 / 假阴性"降为"提示噪声 + 真跑受阻"，但**仍不闭环**。文档 2445 字节。

## 四、遗留/未做

① WMIC 策略未放开（统筹/用户侧）；② 真跑握手证据缺（无法在拦截下取得）；③ 未改脚本探测口径（避免规避策略）；④ 未新增缺陷档案（非代码缺陷）；⑤ 未验证放开后 realrun 的预期输出；⑥ 未向安全策略方提交放开申请（属统筹外联）。

## 五、工程备注

本轮新增一条实证：`realrun_launch_check` 同样被拦。这条比前几轮的"仅 doctor 提示"更硬，可支撑统筹向安全策略方申请放开的理由；建议放开时同步留一份 realrun 输出，便于日后销注记。

---

## 验收日志

```text
$ stat -c%s docs/WMIC拦截处置落地_381Q.md
2445

$ grep -rn "wmic\|WMIC" scripts gw | wc -l
1
$ grep -rn "WMIC" scripts gw | head -1
scripts/emulator_doctor.py:37:# TASK-381-S：...（WMIC 被安全策略拦截后...）   # 注释，非调用

$ python scripts/emulator_doctor.py 2>&1 | tail -5
PROGRAM BLOCKED BY SECURITY POLICY - The sandbox prevented a program on the
configured Program Blacklist from starting:
  - WMIC.exe (C:\Windows\System32\wbem\WMIC.exe)
This block cannot be approved or bypassed from the current command.

$ python scripts/realrun_launch_check.py --help 2>&1 | tail -3
（同一 WMIC 拦截提示；--help 亦未返回）

# 阈值比对：WMIC 调用点 0（阈值 =0）→ 通过；闭环判定 0/1（策略未放开）→ 维持注记
```
