# 任务 322-O：待办清单 v2.6 + ROADMAP v2.3 同步

## 1. 适用账号
02 线（规范/校验器/工具链/目录系统），单账号执行，全程零联网零下载。

## 2. 前置（绝对路径）
- D:\work\02\repo\docs\1x待办清单_v1.md（母本，现 v2.5）
- D:\work\02\repo\docs\ROADMAP.md（现 v2.2）
- D:\work\02\repo\docs\第三批点头后执行链总衔接卡_v2.md（322-A，本轮流）
- D:\work\02\repo\docs\第四批目录id在册复核卡_v3.md（322-D）
- D:\work\01\repo\01\scripts\verify_all.py

## 3. 交付物
1. D:\work\02\repo\docs\1x待办清单_v1.md → v2.6：§七镜像健康续记、§九第三批续记（322-A/B/C 滚动）、
§十一第四批续记（322-D/E/F 滚动）、B-4/A-4/C-3 v2.6 复核（结论不变不勾销）。
2. D:\work\02\repo\docs\ROADMAP.md → v2.3：§三当前进度更新（第三批执行链 + 第四批滚动），仅状态不新增方向。

## 4. 验收
py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache → 73/73 通过、RC=0；
py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py → REF-01~04 全 0、FAIL 0。
贴两段日志。

## 5. 红线
零联网零下载；只更新状态、不销账未满足项；不新增方向；只改 02 目录。

## 6. 预算
≤240

## 7. 完成报告路径
D:\work\02\repo\docs\TASK-322-O_完成报告.md

## 8. 自包含
本任务自包含：两份母本路径、版本号（v2.6/v2.3）、各章节续记口径、验收命令、红线均已给出；
若本轮 A/D 卡登记了「用户已点头/BlackBerry 已补录」等新状态，据实写入对应章节，否则仅滚动注记。
