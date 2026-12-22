# 任务 60-B（05 线 2/2）：Neo Geo MVS 街机柜设备包生产（街机类首台）

> 适用账号：05 线。前置：60-A（可并行）。高影响力：街机厅第一台=框体+基板双层——验证"柜体级大部件拆解"的最佳样本。
> demo_mode 起步（MAME neogeo 为预留真跑后端，红线照旧）。

## 一、交付物（`D:\work\05\repo\content\neo-geo-mvs\`）

1. `meta.json`（era 1990；category=game-console 或按 57-A 定稿加 arcade 类码——以定稿为准）；`runtime.json`（demo_mode；display=external_crt+speaker+led；1P/2P 摇杆输入映射合法）；
2. `assemblies/` 占位盒 **7 件**——**柜体级构思**：框体（立式木板+灯箱）、CRT 屏模组、控制台（摇杆+6 键布局尺寸）、MVS 基板（卡带双槽位标注）、卡带（大卡尺寸）、投币机构、电源；节点名=node_id、真实尺寸；
3. `annotations/annotations.json` ≥35 条（投币文化、换卡不停机、SNK 十年基板讲锚）；
4. `encyclopedia.md` ≥2500 字（MVS 街机/AES 家用双轨、格斗年代）；THIRD_PARTY 三件套；
5. validate **FAIL 0**；尺寸对照表。

## 二、消耗条款

同 25/30/45 系列（文案成品级、≥2 轮、红线、预留接线说明）。

## 三、完成报告（`docs/TASK-60B_完成报告.md`）

含 TASK-60 两份总收尾；柜体级拆解与 depth_model §2 七类目的对照；开放问题。