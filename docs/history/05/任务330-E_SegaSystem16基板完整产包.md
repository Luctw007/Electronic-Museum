# 任务 330-E · Sega System 16 基板完整产包

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\SegaSystem16基板产包准备卡_v1.md`（330-D 产出）
- `D:\work\05\repo\content\sega-system16\assemblies\`（5 件低模 gltf 沿用）
- `D:\work\05\repo\content\neo-geo-mvs\`（基板线产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\sega-system16\` 完整产包：meta.json / runtime.json / annotations（≥30 条）/ encyclopedia.md（≥2500 汉字）/ THIRD_PARTY（FR-E3）+ 沿用现有 5 件 gltf；目录 G-AC-000080 回填 planned→done、device_id=sega-system16。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] meta：id=sega-system16 / era=1985 / category=game-console / manufacturer=Sega
- [ ] runtime：media_hint=cartridge / output_sinks 单视频 crt_external / input_map 投币+方向+按钮
- [ ] assemblies 5 件沿用（mesh_ref 指向现有 gltf，不重复建模、不另造低模）
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 标注 FR-E3
- [ ] 目录 G-AC-000080 planned→done、device_id=sega-system16（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（FR-E3 只清单级引用，MAME `sys16` 驱动候选 [需核实]）；不编造史实；只改 05 目录；禁低质；gltf 沿用 310 产物、不另造；media_hint=cartridge 枚举直取。

## 6. 预算
300（完整产包但 gltf 沿用 310 产物，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-330-E_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 330-D 准备卡与 neo-geo-mvs 体例；gltf 沿用现有产物、无需另行低模任务；可独立 validate 验收。
