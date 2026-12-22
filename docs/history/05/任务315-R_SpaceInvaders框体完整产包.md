# 任务 315-R · Space Invaders 街机框体完整产包（含低模）

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 315-R · 待认领 · 产包轮次豁免。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，产包轮次豁免。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\街机经典名作框体产包准备卡_v1.md`（305-N 字段口径，本任务以此为准）
- `D:\work\05\repo\docs\research\arcade-10\街机暗房展签资材_10条.md`（百科底本，仅事实索引）
- `D:\work\05\repo\content\pac-man-arcade\`（街机框体产包体例母本，310-R 先例）

## 3. 交付物
`D:\work\05\repo\content\space-invaders-arcade\`：先建 `assemblies/` 8 件低模 gltf + MESHES.md（cabinet / control_panel / coin_door / crt_display / joystick / button / mainboard / speaker，节点名 = node_id，纯色无贴图；识别件 coin_door 投币门、joystick 左右移动摇杆、button 发射键），再建 meta.json（id=space-invaders-arcade / era=1978 / category=arcade / manufacturer=Taito / 8 assemblies + 4 components：i8080_cpu/graphics_chip/sound_chip/coin_mechanism）、runtime.json（emulator=none / media_hint=none / output_sinks=crt_display+speaker / input_map 3 动作：左移/右移/发射）、annotations.json（≥30 条 role+flow+anim）、encyclopedia.md（≥2500 汉字）、THIRD_PARTY.md（三件套 + 街机 ROM 红线 FR-E3）；目录回填 G-AC-000002 status planned→done、device_id null→space-invaders-arcade。

## 4. 验收（可执行核对清单）
- [ ] 8 件 gltf 顶点 >100 且 <4000；节点名 == node_id；baseColorFactor 0–1；无贴图
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] `python D:\work\01\repo\02\tools\validate\validate.py content/space-invaders-arcade` 全 PASS
- [ ] `python D:\work\01\repo\02\tools\validate\model_check.py content/space-invaders-arcade` 全 PASS
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:space-invaders-arcade` PASS
- [ ] `python D:\work\01\repo\02\tools\validate\catalog_ref_check.py` FAIL 0

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；街机 ROM/BIOS 只清单级引用（FR-E3，emulator 保守 none、media_hint=none）；框体尺寸/参数无来源标 [需核实]；只改 05 目录。

## 6. 预算
积分 ≤400（产包豁免）· 预估 600–700 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-315-R_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含框体 node_id、字段口径、组件拆分与目录回填条目，无需另查外部任务书即可执行。
