# 任务 315-Q · PlayStation Portable 完整产包（含低模）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 315-Q · 待认领 · 产包轮次豁免。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，产包轮次豁免。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\23_NDS与PSP掌机低模样板预研卡.md`（315-D，PSP 节，部件分解/尺寸/配色）
- `D:\work\05\repo\docs\research\console-batch2\25_PSP产包准备卡.md`（315-P 字段口径）
- `D:\work\05\repo\content\pac-man-arcade\`（低模+产包合一体例，310-R 先例）

## 3. 交付物
`D:\work\05\repo\content\psp\`：先建 `assemblies/` 6 件低模 gltf + MESHES.md（chassis / screen / umd_drive / control_buttons / shoulder_buttons / battery_compartment，节点名 = node_id，纯色无贴图；识别件 umd_drive UMD 光盘仓开合、chassis 横置宽屏握持），再建 meta.json（id=psp / era=2004 / category=game-console / manufacturer=Sony / 6 assemblies + 4 components：mips_cpu/gpu/ram/umd_motor 挂 chassis）、runtime.json（emulator=none / media_hint=cd_rom / output_sinks=handheld_lcd+speaker / input_map 8 动作）、annotations.json（≥30 条 role+flow+anim）、encyclopedia.md（≥2500 汉字）、THIRD_PARTY.md（三件套 + BIOS/ROM 红线 + UMD→cd_rom 代指声明）；目录回填 G-HH-000034 status planned→done、device_id null→psp。

## 4. 验收（可执行核对清单）
- [ ] 6 件 gltf 顶点 >100 且 <4000；节点名 == node_id；baseColorFactor 0–1；无贴图
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] `python D:\work\01\repo\02\tools\validate\validate.py content/psp` 全 PASS
- [ ] `python D:\work\01\repo\02\tools\validate\model_check.py content/psp` 全 PASS
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:psp` PASS
- [ ] `python D:\work\01\repo\02\tools\validate\catalog_ref_check.py` FAIL 0

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；PSP 固件/ROM 只清单级引用（emulator 保守 none）；参数无来源标 [需核实]；只改 05 目录。

## 6. 预算
积分 ≤400（产包豁免）· 预估 600–700 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-315-Q_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含掌机 node_id、字段口径、组件拆分与目录回填条目，无需另查外部任务书即可执行。
