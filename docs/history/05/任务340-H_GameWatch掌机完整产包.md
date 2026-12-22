# 任务 340-H · Game & Watch 掌机完整产包（低模随包）

## 1. 适用账号
05 游戏机线（Apple II/游戏机线，轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\38_GameWatch产包准备卡.md`（340-G 产出）
- `D:\work\05\repo\content\wonderswan\`（掌机产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\game-and-watch\` 完整产包（低模随包）：assemblies 低模 gltf（按准备卡拆分）+ MESHES.md；meta / runtime / annotations（≥30 条）/ encyclopedia.md（≥2500 汉字）/ THIRD_PARTY（内置固化 ROM 红线）；目录 G-HH-000001 回填 planned→done、device_id=game-and-watch。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] 低模 gltf 顶点 >100 且 <4000，节点名==node_id，baseColorFactor 0–1 无贴图
- [ ] meta：id=game-and-watch / era=1980 / category=handheld / manufacturer=Nintendo
- [ ] runtime：emulator=none / media_hint=none / output_sinks=internal_lcd / input_map 左右方向+动作键
- [ ] 识别件翻盖外壳 + 单色段式液晶屏在 meta/annotations 中显式登记
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 标注内置固化 ROM 不随附
- [ ] 目录 G-HH-000001 planned→done、device_id=game-and-watch（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（内置固化 ROM 只清单级引用、不随附）；不编造史实；只改 05 目录；禁低质；media_hint=none 枚举降级处理；gltf 低模自建、无贴图。

## 6. 预算
380（完整产包，低模随包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-340-H_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 340-G 准备卡与 wonderswan 体例；低模随本包产出，无需另行低模任务；可独立 validate 验收。
