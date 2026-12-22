# 任务 132（03 线）：Palm Pilot 设备包（定案表 #30 · 通用设备厅第一台）

> 适用账号：03 线（设备内容包与目录）。「智能手机前夜」叙事收尾。

## 一、适用

03 账号。目标：定案表 #30「Palm Pilot 1000（1996，通用设备厅）」入馆——一支笔 + 一块单色屏的 PDA 标杆，摆在 DynaTAC 与 iPhone 之间，演示通道为主。

## 二、前置引用

- 定案表：`D:\work\03\repo\docs\镇馆之宝30台定案表_v1.md` #30（1996 / 通用设备厅 / 待产包）。
- 研究卡：`D:\work\05\repo\docs\research\console-batch2\14_PalmPilot研究卡.md`（05 线 TASK-105A 产出，四史实锚点 / 尺寸依据「需核实」/ 7 部件分解 / 模拟器行 / 三幕串讲）。
- 本线研究卡：`D:\work\03\repo\docs\research\hall-generic\04_PalmPilot.md`（03 线通用设备厅调研卡）。
- 规范：`D:\work\02\repo\docs\规范增补_v0.6.2.md`。
- 目录：`D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v2.jsonl`（现条目 M-PD-000001「Palm Pilot 1000」，status=researching、device_id 空）。

## 三、交付物（均在 `D:\work\03\repo\` 下）

1. `content\palm-pilot\meta.json`：id 与目录反链 device_id 一致（建议 palm-pilot，须登记），era=1996，category=pda 或按现行规范归类，sources 引两卡出处（续编证据号）。
2. `content\palm-pilot\runtime.json`：demo_mode；模拟器槽位 reserved 预留（Mu/PHEM/CloudpilotEmu，许可「需核实」），不下载。
3. `content\palm-pilot\assemblies\`：占位网格 ≥6 件（机身/单色触控屏/主板 DragonBall MC68328/电池仓 AAA×2/触控笔/HotSync 底座）+ `MESHES.md`（尺寸标「需核实」）。
4. `content\palm-pilot\annotations\annotations.json`：≥30 条（128KB 内存、Graffiti 一笔划手写、HotSync 同步底座、触控笔 vs 手指交互演进等锚点）。
5. `content\palm-pilot\encyclopedia.md`：≥2500 汉字；`content\palm-pilot\THIRD_PARTY.md`：三件套。
6. 目录反链：通讯目录 `M-PD-000001` 回填 `device_id` 与 `status=done`。

## 四、验收（贴日志/证据）

- `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:<id>`（id 为 meta 登记值）全 PASS、FAIL 0；不支持时 `--only pkg` 全量贴出该行。
- 目录回填 diff（M-PD-000001 改动前后对照）。

## 五、约束/红线

- 只修改 `D:\work\03\repo`；永不下载 ROM/固件/模拟器二进制。
- 史实不编造，无来源标「需核实」（Palm OS 各模拟器许可一律「需核实」）。
- 设备包三件套齐全：meta / runtime（或 assembly 网格）/ annotations / encyclopedia / THIRD_PARTY。

## 六、预算

≤350 积分（大件）。

## 七、完成报告

`docs/TASK-132_完成报告.md`（≤600 字）。