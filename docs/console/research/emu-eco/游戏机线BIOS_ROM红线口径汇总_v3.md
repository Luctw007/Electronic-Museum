# 游戏机线 BIOS/ROM 红线口径汇总 v3（340 五包补登记）

> 任务 345-K（05 线）· 完成日期：2026-12-05。
> 性质：**红线口径汇总卡 v3**——在 v2（PS/Saturn/N64/DC/PS2 五台 + GameCube/Xbox/Xbox 360/Wii/PS3/Switch 六台）基础上，滚动补登记 **340 轮五包口径**（Defender / Q*bert / Game & Watch / Game Gear / dial-up-modem）；**纯文档汇总，不产包、不改 jsonl、不下载任何 ROM/BIOS，另存 v3 不改 v2。**

## 一、v2 全量沿用（11 台口径表，保持不变）

v1 五台（PlayStation / Sega Saturn / Nintendo 64 / Dreamcast / PlayStation 2）与 v2 六台（GameCube / Xbox / Xbox 360 / Wii / PS3 / Switch）口径表**原文不动**，见 `游戏机线BIOS_ROM红线口径汇总_v2.md`；均 `emulator=none` 保守、BIOS/ROM 只清单级引用。

## 二、340 轮五包红线口径表（滚动增补）

| 包 | 包 id | 介质 | 候选模拟器（需核实） | emulator | 说明 |
|---|---|---|---|---|---|
| Defender | defender-arcade | 街机基板 | MAME `defender` 驱动 | none（保守） | 街机 ROM FR-E3 清单级引用、不随附 |
| Q*bert | qbert-arcade | 街机基板 | MAME `qbert` 驱动 | none（保守） | 街机 ROM FR-E3 清单级引用、不随附 |
| Game & Watch | game-and-watch | 无（media_hint=none） | 无独立模拟器（fan sim / MAME handheld 需核实） | none（保守） | **内置固化 ROM 只标注不随附**、静态展示 |
| Game Gear | game-gear | 卡带 cartridge | MasterGear / MAME gg（需核实） | none（保守） | **卡带游戏 ROM 用户自备（FR-E3）** |
| dial-up-modem | dial-up-modem | 无（media_hint=none） | 无模拟器 | none（保守） | 调制解调器固件不随附、**无介质声明** |

> 五包 `runtime.emulator` 实测均 `none`，`bios_required=false`、`bios_guide_url=null`；BIOS/ROM/卡带游戏/调制解调器固件只清单级引用、未入库、未下载。

## 三、统一口径声明（沿用 v2 三条 + 补强一条）

1. **BIOS/ROM 只清单级引用**：涉及系统固件/游戏 ROM 的主机，产包一律 `emulator="none"`（保守），静态展示 + 可识别件动画。
2. **media_hint 降级标注**：专用介质无 schema 枚举时取最接近值并标注（miniDVD/DVD-ROM/蓝光 → cd_rom；卡带 → cartridge；街机基板/无介质 → none）。
3. **候选模拟器标「需核实」**：候选模拟器仅清单级登记、许可一律「需核实」、不随附二进制；Switch 的 Yuzu/Ryujinx 因法律风险仅清单级标注、不计数。
4. **内置固化 ROM 只标注不随附**（本版补强）：Game & Watch 类段码 LCD 手持机内置固化 ROM，产包**只标注、不随附、不下载**，无独立模拟器、静态展示。

## 四、FR-E3 合规流程引用

红线 FR-E3（`emu-eco/03_街机ROM_BIOS清单级引用.md`）：本仓**永不下载、永不随附** ROM/BIOS，用户在 `slots/` 自备（见 `slots/README.md`）。真跑模拟器时系统固件/游戏 ROM 由用户自备、走合规流程。

## 五、v2 → v3 变更说明

1. 新增「340 轮五包红线口径表」（Defender / Q*bert / Game & Watch / Game Gear / dial-up-modem）。
2. 统一口径声明补强「内置固化 ROM 只标注不随附」一条（第 4 条）。
3. v2 十一台口径表保持不动，本卡独立成 v3 文件、仅做补登记。

## 六、红线自查

本卡纯文档；不下载 ROM/BIOS/二进制/贴图；五包口径均实测（读各包 THIRD_PARTY.md / runtime.json）；只改 05 目录；**另存 v3 不改 v2**。
