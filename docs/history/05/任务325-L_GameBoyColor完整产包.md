# 任务 325-L · Game Boy Color 完整产包

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\31_GBC产包准备卡.md`（325-K 产出）
- `D:\work\05\repo\content\game-boy-color\assemblies\`（325-J 低模）
- `D:\work\05\repo\content\gba\`（GBA 产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`

## 3. 交付物
`D:\work\05\repo\content\game-boy-color\` 完整产包：meta（6 assemblies + 4 components 挂 chassis）、runtime（cartridge / handheld_lcd+speaker / 8 动作）、annotations ≥30 条、encyclopedia.md（≥2500 汉字）、THIRD_PARTY；目录 G-HH-000021 回填 planned→done、device_id=game-boy-color。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] meta：id=game-boy-color / era=1998 / category=handheld / 6 assemblies + 4 components 挂 chassis
- [ ] runtime：media_hint=cartridge / handheld_lcd+speaker / 8 动作
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 标注 BIOS/ROM 红线
- [ ] 目录 G-HH-000021 planned→done、device_id=game-boy-color（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（卡带 BIOS/ROM 只清单级引用）；不编造史实；只改 05 目录；禁低质；media_hint=cartridge 有枚举直取；未改 gltf（沿用 325-J）。

## 6. 预算
380（完整产包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-325-L_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 31 号准备卡、325-J 低模与 GBA 体例，其余自足；可独立 validate 验收。
