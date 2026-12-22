# TASK-386-Q_完成报告（WMIC 拦截处置落地卡）

> 01 工程线 TASK-386-Q 交付。完成日期：2026-12-10。正文字数（不含验收日志）：513。

## 一、任务与口径

维持 WMIC 拦截注记不闭环，登记留待统筹放开策略后补跑 realrun_launch_check。本卡遵循 386 轮统一口径：交付物字节一律 stat 实测；门禁基线为 109/109 通过、rc=0（统筹实测、本轮唯一次），全轮只引此一次读数，本线不逐卡复跑 verify_all；局部自证改用本线只读脚本取真实输出，规避五线并行期的缓存竞争。

## 二、执行动作

① 本线实跑 emulator_doctor.py，核对尾部 WMIC 拦截提示是否真实复现。② 只读检索 scripts 与 gw 下 wmic 字样命中数。③ 核对 realrun 探针跑完但仍只读、不构成真跑证据的口径。④ stat 实测字节并生成完成报告。

## 三、结论与实测

交付物实测 2891 字节。本线实跑 doctor 时尾部真实出现安全策略拦截 WMIC.exe 的提示，证明确未消除；只读检索 wmic 字样仅 1 命中且为 381-S 留下的注释行、非调用点，代码内无 WMIC 调用。realrun_launch_check 本轮可跑完、FAIL 0、rc=0，但脚本头注写明不 Popen 任何真实模拟器进程，只做只读探针，故不能据此销注记。影响面维持提示噪声加真跑取证受阻。

## 四、遗留/未做

三条处置路径沿用历史：放开策略后补跑（推荐、处置权在统筹）、改探测口径为纯标准库（涉及证据口径变更、不擅改）、维持注记（当前采用）。docs/defects 不新增档案，因非代码缺陷。此外本卡未复跑全量门禁 verify_all（五线并行、缓存竞争，统筹已实测一次）；未下载 ROM、BIOS、二进制与贴图，仅作清单级引用；无来源的史实与硬件事实均标注需核实。

## 五、工程备注

本线实测拦截提示仍在，与 381-Q 相比唯一新增事实是 realrun 探针可跑完但仍是只读核对，交付物已如实登记，零口径漂移；未尝试绕过安全策略。

---

## 验收日志

```text
$ stat -c%s docs/WMIC拦截处置落地_386Q.md
2891
$ python scripts/emulator_doctor.py 2>&1 | tail -1
PROGRAM BLOCKED BY SECURITY POLICY - WMIC.exe (C:\Windows\System32\wbem\WMIC.exe)
# 检索 wmic|WMIC：scripts/gw 命中 1（注释行），代码内无调用点
# doctor 汇总 14 项 / 3 阻断 / rc=0，拦截提示不改变三态计数
# 阈值比对：本卡卡内无字节门槛；实测 WMIC拦截处置落地_386Q.md 2891 字节 > 0，文件非空
# 基线（A 卡与全部报告引用此值，注明统筹实测、本轮唯一次）：
$ python 01/repo/01/scripts/verify_all.py --daily --cache   # 统筹实测、本轮唯一次；本线禁跑未执行
结果：109/109 通过    rc=0（100 内容包 + 9 非包步）
# 只读核验缓存 docs/verify_last.json：total 109 / passed 109 / failed 空 / 2026-12-10 03:01:33
```
