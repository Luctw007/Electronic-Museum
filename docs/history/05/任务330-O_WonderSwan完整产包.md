# 任务 330-O · WonderSwan 完整产包

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\35_WonderSwan产包准备卡.md`（330-N 产出）
- `D:\work\05\repo\content\wonderswan\assemblies\`（6 件低模 gltf 沿用，330-M 产出）
- `D:\work\05\repo\content\game-boy-color\`（掌机产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\wonderswan\` 完整产包：meta.json / runtime.json / annotations（≥30 条）/ encyclopedia.md（≥2500 汉字）/ THIRD_PARTY + 沿用 6 件 gltf；目录 G-HH-000024 回填 planned→done、device_id=wonderswan。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] meta：id=wonderswan / era=1999 / category=handheld / manufacturer=Bandai
- [ ] runtime：media_hint=cartridge / output_sinks handheld_lcd+speaker / 8 动作
- [ ] assemblies 6 件沿用（mesh_ref 指向现有 gltf，不重复建模、不另造低模）
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY（cartridge 直取声明 + BIOS/ROM 红线）
- [ ] 目录 G-HH-000024 planned→done、device_id=wonderswan（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（cartridge 直取声明）；不编造史实；只改 05 目录；禁低质；gltf 沿用 330-M 产物、不另造；media_hint=cartridge 枚举直取。

## 6. 预算
320（完整产包但 gltf 沿用 330-M 产物，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-330-O_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 330-N 准备卡、330-M 低模与 game-boy-color 体例；gltf 沿用、无需另行低模任务；可独立 validate 验收。
