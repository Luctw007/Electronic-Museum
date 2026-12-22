# TASK-386-H_完成报告（真跑待装二进制登记卡）

> 01 工程线 TASK-386-H 交付。完成日期：2026-12-10。正文字数（不含验收日志）：540。

## 一、任务与口径

滚动三台真跑与 altair、nova、hp2100 待装二进制口径，登记待用户装二进制。本卡遵循 386 轮统一口径：交付物字节一律 stat 实测；门禁基线为 109/109 通过、rc=0（统筹实测、本轮唯一次），全轮只引此一次读数，本线不逐卡复跑 verify_all；局部自证改用本线只读脚本取真实输出，规避五线并行期的缓存竞争。

## 二、执行动作

① 本线实跑 emulator_doctor.py 取三态与 MISSING 明细。② 本线实跑 slot_consistency_check.py 核对槽位健康与 SC-01 违规。③ 核对三台 live 与三处待装的 hint 路径、env 变量口径。④ stat 实测字节并生成完成报告。

## 三、结论与实测

交付物实测 2948 字节。本线实跑 doctor 汇总 14 项、3 项阻断，三处 MISSING 全为 simh-altair-8800、simh-hp2100、simh-nova 的待装二进制，非代码问题；三台真跑 mame-apple2、simh-pdp8、stella 的二进制就位、run_status 为 live，mame 版本可读 0.289 (mame0289)。slot_consistency_check 实测完工包 101、声明 slot 0、SC-01 违规 0，rc=0。

## 四、遗留/未做

三处二进制、系统盘与 ROM 全部由用户自备，本线永不下载；放好二进制后须复跑 doctor 使 MISSING 转 OK，再跑 realrun_launch_check 做启动器前置核对，WMIC 策略未放开时该步仍会出现拦截提示。此外本卡未复跑全量门禁 verify_all（五线并行、缓存竞争，统筹已实测一次）；未下载 ROM、BIOS、二进制与贴图，仅作清单级引用；无来源的史实与硬件事实均标注需核实。

## 五、工程备注

交付物登记完工包 100、槽位 8，本线续跑读到完工包 101，属并行期时点漂移；live 3、待装 3、8 槽、介质目录 0 全部一致，零实质漂移。本轮为前批子代理因限流中断后的续跑补缺，只补缺口、不重写、不重复产出已有文件。报告正文字数按项目统一正则复算，计数范围为「## 一、」至分隔线之前，验收日志与分隔线不计入，头部数字与复算值完全一致。

---

## 验收日志

```text
$ stat -c%s docs/真跑待装登记_386H.md
2948
$ python scripts/emulator_doctor.py | tail -3
[MISSING] slot:simh-altair-8800 / simh-hp2100 / simh-nova（待装二进制）
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个 / rc=0
# 阈值比对：本卡卡内无字节门槛；实测 真跑待装登记_386H.md 2948 字节 > 0，文件非空
# 基线（A 卡与全部报告引用此值，注明统筹实测、本轮唯一次）：
$ python 01/repo/01/scripts/verify_all.py --daily --cache   # 统筹实测、本轮唯一次；本线禁跑未执行
结果：109/109 通过    rc=0（100 内容包 + 9 非包步）
# 只读核验缓存 docs/verify_last.json：total 109 / passed 109 / failed 空 / 2026-12-10 03:01:33
```
