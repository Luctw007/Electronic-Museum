# 任务 325-E · Apple II 游戏摇杆内容产包（准备卡落地）

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\28_游戏摇杆产包准备卡.md`（320-R 已备，字段清单/目录方案/接口红线齐）
- `D:\work\05\repo\content\apple-ii\`（meta.json 内 `game_port` / `input_map` 现状母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\apple-ii-joystick\` 完整产包：assemblies（base/stick/button/cable/base_plate）+ MESHES.md；meta / runtime / annotations / encyclopedia.md（≥2500 汉字）/ THIRD_PARTY；目录 P-IN-000013 回填 planned→done、device_id=apple-ii-joystick。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] meta：id=apple-ii-joystick / era=1977 / category=input-device / media_hint=none（无介质显式说明）/ output_sinks 无（纯输入）
- [ ] components 按 28 号卡：stick_switch / button_switch / cable
- [ ] 接口红线 game_port 清单级引用；annotations ≥30 条；encyclopedia ≥2500 汉字
- [ ] 目录 P-IN-000013 planned→done、device_id=apple-ii-joystick（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；不编造史实；只改 05 目录；禁低质；纯输入外设 media_hint=none、output_sinks 无均显式标注；接口参数无来源标 [需核实]。

## 6. 预算
380（完整产包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-325-E_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 28 号准备卡（已产出）与 apple-ii 包 meta.json 现状，其余自足；可独立 validate 验收。
