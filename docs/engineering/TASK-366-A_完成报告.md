# TASK-366-A 完成报告

## 任务
366 轮 A~T 20 卡开门总纲：登记各卡主题与交付落点、汇总全轮前置、衔接 361 轮遗留，跑一次全量门禁作基线。

## 执行
1. 读全 20 张任务书（366-A~T），确认本轮含一项新动作：366-B m0/m1b 稳定性复验，其余为 361 轮滚动复核。
2. 跑门禁基线：`verify_all --daily --cache` → 106/106 通过 rc=0（97 完工包）；release_check 硬断言 FAIL 0 处 rc=0。
3. 快脚本：slot_consistency 完工包 97/SC-01 违规 0、gen_defects closed 6/open 2、msg_inventory 未登记 0、gd MISS 0/FAIL 0、device_budget PASS 9/SKIP 2/FAIL 0、scale_bench 4.150s。

## 结论
门禁基线全绿（106/106）；366-B 复验定位并修复 m0 回滚/save 两处竞态，修复后门禁 m0/m1b 均 PASS。

## 交付物
- docs/366批次登记卡.md（新增，20 卡总纲表 + 前置清单 + 361 遗留衔接 + 门禁基线）。

## 遗留/未做
- 完工包动态漂移：361 轮 96 → 本轮 97（他线持续入账）。
- 其余遗留（用户侧四项、第三批四台、三台真跑、WMIC、镜像滞后）延续 361 清单，滚动登记。
