# 任务 30-A（05 线 1/2）：FC/NES 设备包生产（游戏机厅第二台）

> 适用账号：05 线。前置：任务25 完成（atari-2600 包 0 FAIL + 建模参数冻结）。
> 依据：console-batch1/02_FamicomNES.md（预研）与 02 线 v0.3。
> 定档：**1983 Famicom（家用红白机）** 为本体（NES 前装卡匣差异在百科与 annotations 覆盖，报告说明）。

## 一、交付物（`D:\work\05\repo\content\famicom\`）

1. `meta.json`（era 1983；localized；日版红白配色面板字段预留）；
2. `runtime.json`（demo_mode 起步；display＝external_crt（电视输出，240i 信号域差异注明）；input_map：十字键/AB/Start/Select+2P 扩展，键全合法（对象形态））；
3. `assemblies/` 占位盒 **6 件**：上壳（红白）、下壳、主板（2A03/PPU 位标注）、卡带仓、卡带（剖面展示 60pin）、手柄×2 合件；节点名=node_id、真实尺寸对照档案；
4. `annotations/annotations.json`（卡带插拔、可扩展 15pin 端口、麦克风 2P 等趣点 Inspect ≥30 条）；
5. `encyclopedia.md`（≥2500 字：83 年游戏业复苏、PPU 卷轴与精灵、硬件扩张生态）；
6. `THIRD_PARTY.md` 三件套。

## 二、硬件验收

02 线 validate **FAIL 0**；尺寸对照表；model_check（若 27-A 已产出）附日志；Mesen 真跑仅写预留说明（不下载）。

## 三、消耗条款

文案成品级；≥2 轮迭代；红线照旧；不改他线文件。

## 四、完成报告（`docs/TASK-30A_完成报告.md`）

定档理由、尺寸对照、与 atari-2600 的展呈并列建议（游戏机厅动线雏形）、开放问题。