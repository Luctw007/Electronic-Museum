# 任务 340-C · Defender 街机内容产包（低模随包）

## 1. 适用账号
05 游戏机线（Apple II/游戏机线，轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\Defender街机框体低模样板预研卡_v1.md`（340-B 产出）
- `D:\work\05\repo\content\centipede-arcade\`（街机框体产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\defender-arcade\` 完整产包（低模随包）：assemblies 低模 gltf（按预研卡拆分件数）+ MESHES.md；meta / runtime / annotations（≥30 条）/ encyclopedia.md（≥2500 汉字）/ THIRD_PARTY（FR-E3）；目录 G-AC-000008 回填 planned→done、device_id=defender-arcade。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] 低模 gltf 顶点 >100 且 <4000，节点名==node_id，baseColorFactor 0–1 无贴图
- [ ] meta：id=defender-arcade / era=1981 / category=arcade / manufacturer=Williams
- [ ] runtime：media_hint=none / input_map 含 7 动作（move_up/move_down/reverse/thrust/fire/smart_bomb/hyperspace）
- [ ] 识别件双摇杆多键控台在 meta/annotations 中显式登记
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 标注 FR-E3
- [ ] 目录 G-AC-000008 planned→done、device_id=defender-arcade（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（FR-E3 只清单级引用，MAME `defender` 候选 [需核实]）；不编造史实；只改 05 目录；禁低质；media_hint=none 显式标注；gltf 低模自建、无贴图。

## 6. 预算
380（完整产包，低模随包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-340-C_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 340-B 预研卡与 centipede-arcade 体例；低模随本包产出，无需另行低模任务；可独立 validate 验收。
