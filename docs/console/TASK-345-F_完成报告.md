# TASK-345-F 完成报告（345-F · apple-ii 序列总索引 v5）

## 1. 交付物与字节数

`docs/research/apple-ii/43_apple-ii序列总索引_v5.md` 已落盘，字节数（只读）：**2866**（目标 >1500）。

## 2. 两卡登记行与外设 12 台复核行

- 两卡登记行：家电外设谱系续_345I、通信外设谱系续_345J。
- 外设 12 台复核行：5 家电（dvd-player/cd-player/vhs-vcr/walkman-tpsl2/crt-tv）+ 7 外设（apple-ii-joystick/apple-ii-gamepad/dial-up-modem/crt-monitor/monochrome-monitor/floppy-drive-525/dot-matrix-printer），逐台 device_id，12 台不变。
- v4→v5 变更说明行：新增两卡登记、外设 12 台不变、另存 v5 不改 v4。

## 3. 执行说明

以 `42_apple-ii序列总索引_v4.md`（10–41 号）为母本，补登 345 轮两卡（345-I 家电外设续、345-J 通信外设续），done 实测以 `家电影音与外设大类_目录_v2.jsonl` 实扫为准滚动复核（12 台不变）。另存 v5 不改 v4。

## 4. 红线自检

纯索引；不产包、不改 jsonl、不下载任何东西；另存 v5 不改 v4；只改 `D:\work\05\`。

## 5. 遗留/未做

345-P 家电/通信候选仅登记未产包（done 数不变）。
