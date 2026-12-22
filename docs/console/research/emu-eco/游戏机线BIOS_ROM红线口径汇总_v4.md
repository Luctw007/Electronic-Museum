# 游戏机线 BIOS/ROM 红线口径汇总 v4（350 轮增补）

> 任务 350-K（05 线）· 完成日期：2026-12-06。
> 性质：**红线口径汇总卡 v4**——在 v3（v1 五台 + v2 六台 + 340 五包口径）基础上，滚动增补 **350 轮 apple-ii/apple-iie 转正两包 + S279/S280 两卡**的 ROM/BIOS 红线口径；**纯文档汇总，不产包、不改 jsonl、不下载任何 ROM/BIOS，另存 v4 不改 v3。**

## 一、v3 全量沿用（不变）

v1 五台（PS/Saturn/N64/DC/PS2）、v2 六台（GameCube/Xbox/Xbox 360/Wii/PS3/Switch）、340 五包（Defender/Q*bert/Game & Watch/Game Gear/dial-up-modem）口径表**原文不动**，见 `游戏机线BIOS_ROM红线口径汇总_v3.md`。

## 二、350 轮四组红线口径表（滚动增补）

| 对象 | 包 id / 卡 | ROM/固件 | 口径 |
|---|---|---|---|
| Apple II | apple-ii | Monitor ROM / Integer BASIC ROM | 受版权保护，不入库不下载、仅清单级引用（FR-E3） |
| Apple IIe | apple-iie | Monitor ROM / Applesoft BASIC ROM | 同上 FR-E3 口径 |
| Macintosh II | S279 研究卡 | Macintosh 系统 ROM / System 软件 | 只清单级引用、不随附不下载；模拟器候选需核实；产包 emulator=none 保守 |
| 中华学习机 | S280 短卡 | 内置固化 ROM/BASIC | 只标注不随附；整机百科需补、无来源参数标「需核实」 |

> **Apple v. Franklin 判例**（Apple II 软盘可复制引发的盗版之争，1983）为「ROM 代码受版权保护」的法律依据 [S11]。
> apple-ii/apple-iie 两包转正后 `runtime.emulator` 口径：apple-iie 为 `mame`（bios_required=true，ROM 用户自备）；apple-ii 为早期包、静态展示为主。

## 三、统一口径声明（沿用 v3 四条）

1. **BIOS/ROM 只清单级引用**：涉及系统固件/游戏 ROM 的主机，产包一律 `emulator="none"`（保守）或真跑时 ROM 用户自备。
2. **media_hint 降级标注**：专用介质无 schema 枚举时取最接近值并标注。
3. **候选模拟器标「需核实」**：候选模拟器仅清单级登记、许可一律「需核实」、不随附二进制。
4. **内置固化 ROM 只标注不随附**：Apple II/IIe/中华学习机类内置固化 ROM，**只标注、不随附、不下载**。

## 四、FR-E3 合规流程引用

红线 FR-E3（`emu-eco/03_街机ROM_BIOS清单级引用.md`）：本仓**永不下载、永不随附** ROM/BIOS，用户在 `slots/` 自备（见 `slots/README.md`）。真跑时系统固件/游戏 ROM 由用户自备、走合规流程。

## 五、v3 → v4 变更说明

1. 新增「350 轮四组红线口径表」（apple-ii / apple-iie / S279 Macintosh II / S280 中华学习机）。
2. 补强 Apple v. Franklin 判例作为 ROM 版权法律依据的引用。
3. v3 全量沿用，本卡独立成 v4 文件、仅做补登记。

## 六、红线自查

本卡纯文档；不下载 ROM/BIOS/二进制/贴图；四组口径实测（读 apple-ii/apple-iie THIRD_PARTY.md + encyclopedia.md、S279/S280 研究卡/短卡）；**另存 v4 不改 v3**；只改 05 目录。
