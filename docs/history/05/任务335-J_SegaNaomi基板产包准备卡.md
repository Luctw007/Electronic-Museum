# 任务 335-J · Sega Naomi 基板产包准备卡

## 1. 适用账号
05 游戏机线（Apple II/游戏机线，轻量化线）。只改 `D:\work\05\`，纯准备零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\arcade-10\SegaSystem16基板产包准备卡_v1.md`（Sega 基板准备卡体例母本）
- `D:\work\05\repo\content\sega-system16\`（基板产包体例母本）
- `D:\work\05\repo\docs\research\arcade-10\街机10台_参数卡_v1.md`（Naomi 参数，第 7 行）
- `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-AC-000087 实扫）

## 3. 交付物
`D:\work\05\repo\docs\research\arcade-10\SegaNaomi基板产包准备卡_v1.md`（>2500 字节）：产包字段清单 + assemblies 拆分方案 + components 拆分 + 目录方案 + FR-E3 红线。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/assemblies/components/目录方案/红线）
- [ ] id=sega-naomi / era=1998 / manufacturer=Sega / category=game-console（对齐 sega-system16）/ media_hint=cd_rom（GD-ROM 无枚举，取 cd_rom 代指，对齐 Dreamcast 先例，显式标注）
- [ ] assemblies 拆分方案登记（mainboard/super_cap/gdrom 驱动等，与 System 16 差异化）；SH-4 CPU 为识别件
- [ ] components 挂载方案（sh4_cpu/graphics_ic/sound_ic 挂 mainboard）；output_sinks 单视频 external_crt
- [ ] 目录 G-AC-000087 回填方案（不落地）；不改 jsonl、不产包、不建模

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（FR-E3 只清单级引用，MAME `naomi` / Demul 驱动候选 [需核实]）；不编造史实（基板参数沿用 arcade-10 参数卡、敏感值标 [需核实]）；只改 05 目录；禁低质；media_hint=cd_rom 为 GD-ROM 无枚举时的降级代指（不另造枚举值）。

## 6. 预算
40（轻量文档档，25–40 积分；预算栏 ≤230）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-335-J_完成报告.md`（500–600 字）。

## 8. 自包含
纯准备卡，仅依赖 System 16 准备卡体例、sega-system16 产包字段口径、参数卡与目录实扫，可独立验收；产包由 335-K 承接。
