# 任务 325-D · Ms. Pac-Man 街机内容产包（低模）

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\Frogger与MsPacMan街机框体低模样板预研卡_v1.md`（325-B 产出）
- `D:\work\05\repo\content\pac-man-arcade\`（Pac-Man 产包体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\ms-pac-man-arcade\` 完整产包：assemblies 8 件低模 gltf + MESHES.md；meta / runtime / annotations / encyclopedia.md（≥2500 汉字）/ THIRD_PARTY（FR-E3）；目录 G-AC-000016 回填 planned→done、device_id=ms-pac-man-arcade。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] 8 件低模 gltf 顶点 >100 且 <4000，节点名==node_id，无贴图
- [ ] meta：id=ms-pac-man-arcade / era=1982 / category=arcade / manufacturer=Midway
- [ ] runtime：media_hint=none / input_map 4 动作（move_left/move_right/move_up/move_down）
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 标注 FR-E3
- [ ] 目录 G-AC-000016 planned→done、device_id=ms-pac-man-arcade（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（FR-E3 只清单级引用，MAME `mspacman` 驱动候选 [需核实]）；不编造史实；只改 05 目录；禁低质；media_hint=none 显式标注。

## 6. 预算
380（完整产包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-325-D_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 325-B 预研卡与 Pac-Man 体例，其余自足；低模随本包产出；可独立 validate 验收。
