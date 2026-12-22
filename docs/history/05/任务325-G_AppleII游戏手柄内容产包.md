# 任务 325-G · Apple II 游戏手柄内容产包

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\29_游戏手柄产包准备卡.md`（325-F 产出）
- `D:\work\05\repo\content\apple-ii\`（meta.json 内 `game_port` / `input_map` 现状母本）
- `D:\work\05\repo\content\apple-ii-joystick\`（325-E 摇杆产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`

## 3. 交付物
`D:\work\05\repo\content\apple-ii-gamepad\` 完整产包：assemblies（body/d_pad/buttons/cable/shoulder）+ MESHES.md；meta / runtime / annotations / encyclopedia.md（≥2500 汉字）/ THIRD_PARTY；目录 P-IN-000008 回填 planned→done、device_id=apple-ii-gamepad。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] meta：id=apple-ii-gamepad / era=1980 / category=input-device / media_hint=none（无介质显式说明）/ output_sinks 无
- [ ] components：body / d_pad / buttons / cable / shoulder 五件齐全
- [ ] 接口红线 game_port 清单级引用；annotations ≥30 条；encyclopedia ≥2500 汉字
- [ ] 目录 P-IN-000008 planned→done、device_id=apple-ii-gamepad（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；不编造史实；只改 05 目录；禁低质；纯输入外设 media_hint=none、output_sinks 无显式标注；接口参数无来源标 [需核实]。

## 6. 预算
380（完整产包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-325-G_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 29 号准备卡、325-E 摇杆体例与 apple-ii 包 meta 现状，其余自足；可独立 validate 验收。
