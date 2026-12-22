# 任务 131（03 线）：NeXT 设备包（定案表 #29 · 工作站厅第一台）

> 适用账号：03 线（设备内容包与目录）。完成 Amiga/DynaTAC/iPhone 经验。

## 一、适用

03 账号。目标：定案表 #29「NeXT Computer（1988，工作站厅）」入馆——乔布斯创立、孕育万维网的黑色立方体工作站，演示通道为主。

## 二、前置引用

- 定案表：`D:\work\03\repo\docs\镇馆之宝30台定案表_v1.md` #29（1988 / 工作站 / 待产包）。
- 研究卡：`D:\work\03\repo\docs\research\hall-workstation\01_NeXT.md`（TASK-103B 产出，七节体例，含万维网叙事锚点 + 结尾三行序厅定位，证据编号 S91 起续编）。
- 规范：`D:\work\02\repo\docs\规范增补_v0.6.2.md`（内容包与目录规范增补）。
- 目录：`D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl`（现条目 C-WS-000032「NeXT Computer」，status=planned、device_id 空）。
- 参照包：`D:\work\03\repo\content\x68000\`（同量级演示向包）、`D:\work\03\repo\content\iphone\`（demo 通道写法）。

## 三、交付物（均在 `D:\work\03\repo\` 下）

1. `content/next\meta.json`：id=next，era=1988，category=workstation，name zh/en，spec_version 按现行规范，sources 引研究卡出处（S91+ 续编）。
2. `content/next\runtime.json`：demo_mode（演示通道）；模拟器槽位 reserved 预留（Previous/OpenStep 后继，许可「需核实」），不下载、不写二进制。
3. `content/next\assemblies\`：占位网格 ≥5 件（整机/主机塔/显示器/键盘/鼠标/磁光盘位）+ `MESHES.md` 尺寸依据（机身 1 英尺黑色镁合金立方体等，无来源标「需核实」）。
4. `content/next\annotations\annotations.json`：≥30 条（黑色镁合金立方体、NeXTSTEP、万维网首行代码诞生地 CERN 1990、乔布斯创立与被逐后归来等锚点）。
5. `content/next\encyclopedia.md`：≥2500 汉字；`content/next\THIRD_PARTY.md`：三件套（无模拟器留槽位说明）。
6. 目录反链：计算机目录 `C-WS-000032` 回填 `device_id=next`、`status=done`。

## 四、验收（贴日志/证据）

- `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:next` 全 PASS、FAIL 0（工具不识别该 pkg 名时改用 `--only pkg` 全量并贴出 next 行）。
- 目录回填 diff（C-WS-000032 改动前后对照）。

## 五、约束/红线

- 只修改 `D:\work\03\repo`；永不下载 ROM/固件/模拟器二进制。
- 史实不编造，无来源标「需核实」（模拟器许可、机身尺寸一律「需核实」）。
- 设备包三件套齐全：meta / runtime（或 assembly 网格）/ annotations / encyclopedia / THIRD_PARTY。

## 六、预算

≤350 积分（大件）。

## 七、完成报告

`docs/TASK-131_完成报告.md`（≤600 字）。