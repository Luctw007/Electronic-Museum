# 任务 330-G · CRT 显示器完整产包（低模随包）

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯产包零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\32_CRT显示器产包准备卡.md`（330-F 产出）
- `D:\work\05\repo\docs\research\apple-ii\30_显示外设低模样板预研卡.md`（CRT 节尺寸/配色/识别件）
- `D:\work\05\repo\content\crt-tv\meta.json`（显示设备 output_sinks 体例母本）
- `D:\work\02\repo\tools\validate\validate.py` + `model_check.py`
- `D:\work\01\repo\01\scripts\catalog_ref_ci.py`

## 3. 交付物
`D:\work\05\repo\content\crt-monitor\` 完整产包（低模随包）：assemblies 5 件低模 gltf + MESHES.md；meta / runtime / annotations（≥30 条）/ encyclopedia.md（≥2500 汉字）/ THIRD_PARTY；目录 P-MO-000001 回填 planned→done、device_id=crt-monitor。

## 4. 验收（可执行核对清单）
- [ ] `validate.py` 全 PASS、FAIL 0；`model_check.py` FAIL 0；`catalog_ref` FAIL 0
- [ ] 5 件低模 gltf 顶点 >100 且 <4000，节点名==node_id，无贴图
- [ ] meta：era=1976 / manufacturer=多家厂商 / category=display（输出端）/ media_hint=none
- [ ] runtime：output_sinks 单视频 crt_display；input_map 控制旋钮动作（power/brightness/contrast 等）
- [ ] annotations ≥30 条；encyclopedia ≥2500 汉字；THIRD_PARTY 接口红线
- [ ] 目录 P-MO-000001 planned→done、device_id=crt-monitor（回填不新建）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；不编造史实；只改 05 目录；禁低质；media_hint=none 显式标注；接口 RCA/NTSC 仅清单级引用、无来源标 [需核实]。

## 6. 预算
380（完整产包，低模随包，产包豁免 ≤400）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-330-G_完成报告.md`（500–600 字）。

## 8. 自包含
依赖 330-F 准备卡、30 号预研卡与 crt-tv 体例；低模随本包产出；可独立 validate 验收。
