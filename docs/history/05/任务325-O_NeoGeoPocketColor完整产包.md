# 任务 325-O · Neo Geo Pocket Color 完整产包

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\32_NGPC产包准备卡.md`（325-N 产出）
- `D:\work\05\repo\content\neo-geo-pocket-color\assemblies\`（325-M 低模）
- `D:\work\05\repo\content\game-boy-color\`（325-L 产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`

## 3. 交付物
`D:\work\05\repo\content\neo-geo-pocket-color\` 完整产包：meta（6 assemblies + 4 components 挂 chassis）、runtime（cartridge / handheld_lcd+speaker / 8 动作）、annotations ≥30 条、encyclopedia.md（≥2500 汉字）、THIRD_PARTY；目录 G-HH-000023 回填 planned→done、device_id=neo-geo-pocket-color。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] meta：id=neo-geo-pocket-color / era=1999 / category=handheld / 6 assemblies + 4 components 挂 chassis
- [ ] runtime：media_hint=cartridge / handheld_lcd+speaker / 8 动作
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 标注 BIOS/ROM 红线
- [ ] 目录 G-HH-000023 planned→done、device_id=neo-geo-pocket-color（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（卡带 BIOS/ROM 只清单级引用）；不编造史实；只改 05 目录；禁低质；media_hint=cartridge 有枚举直取；未改 gltf（沿用 325-M）。

## 6. 预算
380（完整产包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-325-O_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 32 号准备卡、325-M 低模与 325-L 体例，其余自足；可独立 validate 验收。
