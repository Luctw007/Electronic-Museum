# 任务 330-D · Sega System 16 基板产包准备卡

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯准备零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\街机基板线建模任务卡_v1.md`（System 16 节点分解 5 件）
- `D:\work\05\repo\content\sega-system16\assemblies\`（现有 5 件低模 gltf + MESHES.md，沿用不重造）
- `D:\work\05\repo\content\neo-geo-mvs\meta.json`（基板线产包体例母本）
- `D:\work\05\repo\docs\research\arcade-10\街机10台_参数卡_v1.md`（System 16 参数）
- `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-AC-000080 实扫）

## 3. 交付物
`D:\work\05\repo\docs\research\arcade-10\SegaSystem16基板产包准备卡_v1.md`（>2500 字节）：产包字段清单 + assemblies 沿用方案 + components 拆分 + 目录方案 + FR-E3 红线。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/assemblies/components/目录方案/红线）
- [ ] id=sega-system16 / era=1985 / manufacturer=Sega / category=game-console / media_hint=cartridge（枚举直取显式说明）
- [ ] assemblies 5 件沿用 310 产物（mainboard/cpu/graphics_chip/sound_module/rom_board），不重复建模
- [ ] components cpu/graphics_chip/sound_module 挂 mainboard；runtime output_sinks 单视频 crt_external
- [ ] 目录 G-AC-000080 回填方案（不落地）；不改 jsonl、不产包、不建模

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（FR-E3 只清单级引用，MAME `sys16` 驱动候选 [需核实]）；不编造史实（参数沿用 arcade-10 参数卡、敏感值标 [需核实]）；只改 05 目录；禁低质；media_hint 枚举直取。

## 6. 预算
40（轻量文档档，25–40 积分；预算栏 ≤230）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-330-D_完成报告.md`（500–600 字）。

## 8. 自包含
纯准备卡，仅依赖已产出的建模任务卡、现有 gltf 与目录实扫，可独立验收；产包由 330-E 承接。
