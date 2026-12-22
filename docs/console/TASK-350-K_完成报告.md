# TASK-350-K 完成报告（350-K · BIOS/ROM 红线口径汇总 v4）

## 1. 交付物与字节数

`docs/research/emu-eco/游戏机线BIOS_ROM红线口径汇总_v4.md` 已落盘，字节数（只读）：**3061**（目标 >1500）。

## 2. 四组口径行命中与关键声明

- 四组口径行命中：apple-ii（Monitor ROM/Integer BASIC 不入库不下载 FR-E3）、apple-iie（Monitor ROM/Applesoft BASIC 同口径）、S279（Macintosh 系统 ROM/System 软件只清单级引用、emulator=none 保守）、S280（内置固化 ROM/BASIC 只标注不随附、百科需补）。
- 「另存 v4 不改 v3」声明行：命中。

## 3. 执行说明

以 `游戏机线BIOS_ROM红线口径汇总_v3.md` 为母本，滚动增补 350 轮四组口径；出处实测读 `content/apple-ii`、`content/apple-iie` 的 THIRD_PARTY.md 与 encyclopedia.md（350-B/C 产出），S279/S280 研究卡/短卡（350-D/E 产出）。补强 Apple v. Franklin 判例为 ROM 版权法律依据（S11）。

## 4. 红线自检

纯文档；不下载 ROM/BIOS/二进制/贴图；另存 v4 不改 v3；不产包、不改 jsonl；只改 `D:\work\05\`；零联网。

## 5. 遗留/未做

红线 v5 预留待后续轮次。
