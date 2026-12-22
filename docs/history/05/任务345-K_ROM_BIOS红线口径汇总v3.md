# 任务345-K_ROM_BIOS红线口径汇总v3（345-K · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 345-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
把游戏机线 BIOS/ROM 红线口径汇总滚动至 v3：沿用 v2（305-P 产出），滚动增补 340 轮五包红线口径。只增不改，另存 v3 不改 v2。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\docs\research\emu-eco\游戏机线BIOS_ROM红线口径汇总_v2.md`（母本，glob 已定位）
2. `D:\work\05\repo\docs\research\emu-eco\03_街机ROM_BIOS清单级引用.md`（FR-E3 出处）
3. 340 轮五包实测（只读）：`D:\work\05\repo\content\defender-arcade\THIRD_PARTY.md`、`qbert-arcade\THIRD_PARTY.md`、`game-and-watch\THIRD_PARTY.md`、`game-gear\THIRD_PARTY.md`、`dial-up-modem\THIRD_PARTY.md` 及各自 `runtime.json`

## 三、交付物
`D:\work\05\repo\docs\research\emu-eco\游戏机线BIOS_ROM红线口径汇总_v3.md`（>1500 字节）：
1. v2 全量沿用（PS/Saturn/N64/DC/PS2 五台 + GameCube/Xbox/Xbox 360/Wii/PS3/Switch 六台口径表）；
2. 滚动增补 340 轮五包口径：
   - Defender：街机 ROM FR-E3 清单级引用、MAME defender 驱动需核实、emulator=none 保守；
   - Q*bert：同上，MAME qbert 驱动需核实；
   - Game & Watch：**内置固化 ROM 只标注不随附**、无独立模拟器、静态展示；
   - Game Gear：卡带介质 cartridge、**卡带游戏 ROM 用户自备（FR-E3）**、候选模拟器 MasterGear/MAME gg 需核实；
   - dial-up-modem：调制解调器固件不随附、**无介质声明（media_hint=none）**、无模拟器；
3. 统一口径声明沿用 v2 三条并补强「内置固化 ROM 只标注不随附」一条；
4. v2→v3 变更说明；另存 v3 不改 v2。

## 四、验收证据要求
贴交付物字节数（>1500）+ 五包口径行命中（G&W 内置固化 ROM 不随附、Game Gear 卡带 FR-E3 等）+ 「另存 v3 不改 v2」声明行。

## 五、积分上限
本轮 345-A~T 合计 ≤230；本卡预算 11 积分（轻量文档档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。另存 v3 不改 v2；不产包、不改 jsonl。

## 七、完成报告
`D:\work\05\repo\docs\TASK-345-K_完成报告.md`（500-600 字；贴字节数与口径行；「遗留/未做」段写：红线 v4 预留待后续轮次）。
