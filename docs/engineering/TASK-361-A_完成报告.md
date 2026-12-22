# TASK-361-A 完成报告

## 任务
361 轮 A~T 20 卡开门总纲：登记各卡主题与交付落点、汇总全轮前置、衔接 356 轮遗留，跑一次全量门禁作本轮基线。

## 执行
1. 读全 20 张任务书（361-A~T），确认本轮含两项新动作：361-B m0/m1b 瞬态 FAIL 排查、361-S simh-altair8800 待装二进制登记，其余为 356 轮滚动复核。
2. 跑门禁基线：`verify_all --daily --cache` → 104/104 通过 rc=0（verify_last.json time 23:48:37，total 104/passed 104/failed 0）；`release_check` → 硬断言 FAIL 0 处 rc=0（R6 ready 95/wip 1）。
3. 快脚本：slot_consistency SC-01 违规 0、gen_defects closed 6/open 2、msg_inventory 未登记 0、gd_symbol MISS 0/gd_naming FAIL 0、device_budget PASS 9/SKIP 2/FAIL 0、scale_bench 0.703s。

## 结论
门禁基线全绿，两项新动作均已启动排查/登记。

## 交付物
- docs/361批次登记卡.md（新增，20 卡总纲表 + 前置清单 + 356 遗留衔接 + 门禁基线）。

## 遗留/未做
- 完工包动态漂移：门禁跑时 95 包（104/104），收口时 pkg_registry 已 96 ready（他线 +1 wip 转正），后续基线可能升至 105/105，属他线持续入账，非 01 线问题。
- 其余遗留（用户侧四项、第三批四台、三台真跑、WMIC、镜像滞后）延续 356 清单，滚动登记。
