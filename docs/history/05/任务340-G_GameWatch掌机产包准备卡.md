# 任务 340-G · Game & Watch 掌机产包准备卡

## 1. 适用账号
05 游戏机线（Apple II/游戏机线，轻量化线）。只改 `D:\work\05\`，纯准备零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\console-batch2\37_GameWatch掌机低模样板预研卡.md`（340-F 产出）
- `D:\work\05\repo\docs\research\console-batch2\35_WonderSwan产包准备卡.md`（掌机准备卡体例母本）
- `D:\work\05\repo\content\wonderswan\`（掌机产包体例母本）
- `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-HH-000001 实扫）

## 3. 交付物
`D:\work\05\repo\docs\research\console-batch2\38_GameWatch产包准备卡.md`（>2500 字节）：产包字段清单 + assemblies 拆分 + components 拆分 + 目录方案 + 需核实清单。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/assemblies/components/目录方案/需核实）
- [ ] id=game-and-watch / era=1980 / manufacturer=Nintendo / category=handheld / media_hint=none（枚举降级处理显式说明：无卡带/光盘，取 none）
- [ ] assemblies 拆分对齐 340-F 预研卡；components（按键/屏）挂 case
- [ ] runtime：emulator=none / media_hint=none / output_sinks=internal_lcd / input_map 左右方向+动作键
- [ ] 目录 G-HH-000001 回填方案（不落地）；不改 jsonl、不产包

## 5. 红线
不下载 ROM/BIOS/二进制/贴图（内置固化 ROM 不随附）；不编造史实；只改 05 目录；禁低质；media_hint=none 枚举降级处理显式说明。

## 6. 预算
40（轻量文档档，25–40 积分；预算栏 ≤230）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-340-G_完成报告.md`（500–600 字）。

## 8. 自包含
纯准备卡，仅依赖 340-F 预研卡、WonderSwan 准备卡体例、wonderswan 产包口径与目录实扫，可独立验收；产包由 340-H 承接。
