# 任务 330-K · Centipede 街机内容产包（低模）

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\Centipede街机框体低模样板预研卡_v1.md`（330-J 产出）
- `D:\work\05\repo\content\frogger-arcade\`（街机框体产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\centipede-arcade\` 完整产包（低模随包）：assemblies 8 件低模 gltf（含 trackball 轨迹球控制台）+ MESHES.md；meta / runtime / annotations（≥30 条）/ encyclopedia.md（≥2500 汉字）/ THIRD_PARTY（FR-E3）；目录 G-AC-000006 回填 planned→done、device_id=centipede-arcade。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] 8 件低模 gltf 顶点 >100 且 <4000，节点名==node_id，无贴图
- [ ] meta：id=centipede-arcade / era=1980 / category=arcade / manufacturer=Atari
- [ ] runtime：media_hint=none / input_map 含轨迹球动作（track_up/down/left/right + fire）
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 标注 FR-E3
- [ ] 目录 G-AC-000006 planned→done、device_id=centipede-arcade（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（FR-E3 只清单级引用，MAME `centiped` 驱动候选 [需核实]）；不编造史实；只改 05 目录；禁低质；media_hint=none 显式标注。

## 6. 预算
380（完整产包，低模随包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-330-K_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 330-J 预研卡与 frogger-arcade 体例；低模随本包产出，无需另行低模任务；可独立 validate 验收。
