# 任务 108-A（03 内容线）：iPhone 设备包（定案表 #26，手机厅第二台）

> 适用：03 线。前置：601? 完成 Amiga/DynaTAC 经验。目标：iPhone（初代，2007）内容包——
> 定案表 #26，演示向无模拟器（运行环境用 demo 通道），手机厅"触屏革命"叙事核心。

## 一、交付物（`D:\work\03\repo\content\iphone\`）

1. `meta.json`：id=iphone，era=2007，category=phone，name zh/en，spec_version
   按现行规范（参照 dynatac-8000x 包并升级到最新 schema）；
2. 装配网格：`assemblies/` 5 件（case/display/pcb/battery/dock_connector 或同量级）
   占位盒 + MESHES.md 尺寸依据（初代 iPhone 115×61×11.6mm，3.5 英寸屏）；
3. `annotations/annotations.json` ≥30 条（多点触控、App Store、EDGE、无物理键盘
   争议、2007 发布会锚点等）；
4. `encyclopedia.md` ≥2500 汉字 + `THIRD_PARTY.md` 三件套（无模拟器留槽位说明：
   未来若接入触屏仿真再回填；TOS? iPhone 固件红线——只清单级引用不下载）；
5. 目录反向回填：`docs/catalog/` 通讯 v2 里 iPhone 条目补 `device_id=iphone`、
   `status=done`（若该条目不存在补新条目，id 唯一）。

## 二、验收（贴日志）

- 用统筹门禁自测：`python D:\work\01\repo\01\scripts\verify_all.py --only pkg:iphone`
  全 PASS、FAIL 0（若工具不支持该 pkg 名，用 `--only pkg` 全量并指出 iphone 行）；
- 目录回填 diff。

## 三、约束

- 目标 ≤350 积分；史实不编造，无来源标「需核实」；只改 `D:\work\03\repo\`。

## 四、完成报告（`docs/TASK-108A_完成报告.md`，≤600 字）