# 任务 319-K · PlayStation Vita 完整产包

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 319-K · 待认领 · 产包轮次豁免。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，产包轮次豁免。

## 2. 前置（绝对路径）
- `D:\work\05\repo\content\psvita\assemblies\`（319-I 已建 6 件 gltf，沿用不修改）
- `D:\work\05\repo\docs\research\console-batch2\28_PSVita产包准备卡.md`（319-J 字段口径）
- `D:\work\05\repo\content\psp\`（索尼掌机完整产包体例母本）

## 3. 交付物
`D:\work\05\repo\content\psvita\`：meta.json（id=psvita / era=2011 / category=game-console / manufacturer=Sony / 6 assemblies + 4 components：arm_cortex_a9_cpu/gpu/ram/sound_ic）、runtime.json（emulator=none / media_hint=cartridge / output_sinks=handheld_lcd+speaker / input_map 8 动作）、annotations/annotations.json（≥30 条 role+flow+anim）、encyclopedia.md（≥2500 汉字）、THIRD_PARTY.md（三件套 + BIOS/ROM 红线）；目录回填 G-HH-000046 status planned→done、device_id null→psvita。

## 4. 验收（可执行核对清单）
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] `python D:\work\01\repo\02\tools\validate\validate.py content/psvita` 全 PASS
- [ ] `python D:\work\01\repo\02\tools\validate\model_check.py content/psvita` 全 PASS
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:psvita` PASS
- [ ] `python D:\work\01\repo\02\tools\validate\catalog_ref_check.py` FAIL 0
- [ ] 未新增/修改 gltf（沿用 319-I）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；PSVita 固件/ROM 只清单级引用（emulator 保守 none）；仅改 meta/runtime/annotations/encyclopedia/THIRD_PARTY/目录 jsonl 与本报告。

## 6. 预算
积分 ≤400（产包豁免）· 预估 600–700 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-320-K_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含字段口径、组件拆分与目录回填条目，无需另查外部任务书即可执行。
