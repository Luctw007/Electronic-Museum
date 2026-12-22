# 任务 315-M · Microsoft Xbox One 完整产包

> 05 线（AppleII/游戏机线 · 轻量化线）· 编号 315-M · 待认领 · 产包轮次豁免。

## 1. 适用账号
05 游戏机线；只改 `D:\work\05\`，产包轮次豁免。

## 2. 前置（绝对路径）
- `D:\work\05\repo\content\xbox-one\assemblies\`（315-K 已建 7 件 gltf，沿用不修改）
- `D:\work\05\repo\docs\research\console-batch1\54_XboxOne产包准备卡.md`（315-L 字段口径）
- `D:\work\05\repo\content\xbox-360\`（完整产包体例母本）

## 3. 交付物
`D:\work\05\repo\content\xbox-one\`：meta.json（id=xbox-one / era=2013 / category=game-console / manufacturer=Microsoft / 7 assemblies + 4 components）、runtime.json（emulator=none / media_hint=cd_rom / output_sinks=crt_display+speaker / input_map 8 动作）、annotations/annotations.json（≥30 条 role+flow+anim）、encyclopedia.md（≥2500 汉字）、THIRD_PARTY.md（三件套 + BIOS/ROM 红线 + 蓝光→cd_rom 代指声明）；目录回填 G-HC-000082 status planned→done、device_id null→xbox-one。

## 4. 验收（可执行核对清单）
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --daily --no-ref-hard` 全过 RC=0
- [ ] `python D:\work\01\repo\02\tools\validate\validate.py content/xbox-one` 全 PASS
- [ ] `python D:\work\01\repo\02\tools\validate\model_check.py content/xbox-one` 全 PASS
- [ ] `python D:\work\01\repo\01\scripts\verify_all.py --only pkg:xbox-one` PASS
- [ ] `python D:\work\01\repo\02\tools\validate\catalog_ref_check.py` FAIL 0
- [ ] 未新增/修改 gltf（沿用 315-K）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；Xbox One 固件/ROM 只清单级引用（emulator 保守 none）；仅改 meta/runtime/annotations/encyclopedia/THIRD_PARTY/目录 jsonl 与本报告。

## 6. 预算
积分 ≤400（产包豁免）· 预估 600–700 字。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-315-M_完成报告.md`（500–600 字）。

## 8. 自包含
本任务书含字段口径、组件拆分与目录回填条目，无需另查外部任务书即可执行。
