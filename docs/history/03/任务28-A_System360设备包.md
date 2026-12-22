# 任务 28-A（03 线 1/2）：IBM System/360 设备包生产（大型机厅第二台）

> 适用账号：03 线。前置：任务23 完成（pdp8 包 0 FAIL + 四包参数补全）。
> 依据：hall-mainframe/01_System360.md（预研）与 02 线 v0.3 规范（27-B 若同轮定稿则以 v0.3；未定稿按 v0.2.1，报告注明）。

## 一、交付物（`D:\work\03\repo\content\system360\`）

代表机型取 **S/360 Model 30**（体积适中、资料足，报告写明定档理由）：
1. `meta.json`（era 1964；localized）；
2. `runtime.json`（demo_mode 起步；主 display=indicator_lamps（控制台灯组）；典型操作键 legal）；
3. `assemblies/` 占位盒 glTF **5-6 件**：console（双 CRT 操作台）、CPU 机柜（含微程序 ROM 标注）、磁带机×2 阵列（2415 机型档案值）、读卡机、打印机——节点名=node_id、真实尺寸（取自 01_System360.md 档案逐条对照）；
4. `annotations/annotations.json`：控制台旋钮/灯组/卡阅读器送卡动作 Inspect 文案 ≥35 条；
5. `encyclopedia.md`（≥2500 字，IBM 360 兼容家族史/微程序设计/OS/360）；
6. `THIRD_PARTY.md` 三件套。

## 二、硬件验收

02 线 validate → **FAIL 0**；尺寸对照表（档案值 vs 占位盒）逐条目；model_check（若 27-A 已产出）跑一遍附日志。

## 三、消耗条款

文案成品级；≥2 轮迭代；Hercules 真跑仅写"预留接线说明"（不下载）；不改他线文件。

## 四、完成报告（`docs/TASK-28A_完成报告.md`）

定档理由、尺寸对照表、Hercules 衔接说明、开放问题。