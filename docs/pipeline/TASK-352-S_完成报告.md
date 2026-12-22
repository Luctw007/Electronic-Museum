# TASK-352-S 完成报告

## 一、任务
接 342-P 滚动 v2：复核 v0.3 建模网格章三档预算表与 depth_model 预算口径是否一致，滚动登记两套口径对照与漂移、差距清单现状。只复核登记，不改任何母本文件。

## 二、交付物
`D:\work\02\repo\docs\建模预算口径复核_352S.md`（新增，滚动 v2）：
① 两套口径对照表滚动（沿用 342-P：轴不同、单位不同，不可直接比大小）；
② 顶点 vs 三角面单位未统一登记（维持待统筹裁决）；
③ budget_check.py 现状复核（单 glTF --level 检查，六项强化点均未实现）；
④ 复核结论与建议（口径归属/单位统一/v0.3 收口时机待统筹）。

## 三、验收证据（三段）
```
① budget_check.py --help → usage: budget_check.py [-h] [--level {L1,L2,L3,L4}] gltf_path
② tests/run_tests.py → PASS 21，FAIL 0
③ catalog_ref_check → REF-01~04 全 0、FAIL 0
```

## 四、遗留/未做
- **单位换算口径待裁决**：顶点↔三角面换算（三角面≈顶点/2）待统筹，不擅定。
- **v0.3 正式版收口待统筹**：仍草案态、budget_check 整包聚合为最大缺口。
- 未改 depth_model.md、未改预算表数字、未改 budget_check.py；未做任何 git 操作。
