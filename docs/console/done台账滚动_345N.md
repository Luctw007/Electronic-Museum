# done 台账滚动卡（345-N）

> 任务 345-N（05 线）· 完成日期：2026-12-05。
> 性质：**done 台账滚动卡**——42+11 基线逐台复核 + 340 轮五包登记 + 345 轮登记项（研究卡/候选只登记不产包）；**只增不改、只登记不分配**。

## 一、基线复核 42+11（对照 63 号卡，逐台 device_id）

| 前缀 | 台数 | device_id（逐台） |
|---|---|---|
| G-HC 家用机 | 18 | atari-2600、famicom、sega-md、sfc、sega-saturn、playstation、nintendo-64、sega-dreamcast、playstation-2、gamecube、xbox、xbox-360、wii、playstation-3、wii-u、playstation-4、xbox-one、nintendo-switch |
| G-HH 掌机 | 9 | game-boy、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita |
| G-AC 街机 | 15 | space-invaders-arcade、asteroids-arcade、pac-man-arcade、centipede-arcade、missile-command-arcade、donkey-kong-arcade、frogger-arcade、tempest-arcade、galaga-arcade、ms-pac-man-arcade、neo-geo-mvs、cps1、cps2、sega-system16、sega-naomi |
| 家电 | 5 | dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv |
| 外设 | 6 | apple-ii-joystick、apple-ii-gamepad、crt-monitor、monochrome-monitor、floppy-drive-525、dot-matrix-printer |

> 合计 42 台游戏机 + 11 台家电外设，与 63 号卡、目录 v2 实测一致。

## 二、340 轮登记 +5（现 done 46+12）

| 产包 | 目录条目 | 归属 |
|---|---|---|
| defender-arcade | G-AC-000008 | G-AC（经典名作线） |
| qbert-arcade | G-AC-000017 | G-AC（经典名作线） |
| game-and-watch | G-HH-000001 | G-HH（Game & Watch 系） |
| game-gear | G-HH-000009 | G-HH（Game Gear 系） |
| dial-up-modem | P-IN-000021 | 外设（7 外设之一） |

> 现 done **46+12**：G-HC 18 / G-HH 11 / G-AC 17 + 5 家电 7 外设。

## 三、345 轮登记项（仅登记、不产包）

1. **S277_Atari1040ST研究卡**、**S278_CommodoreAmiga3000短卡**：仅登记研究卡/短卡，不产包、不 allocate（目录 id 占位 C-PC-0000xx）。
2. **345-P 五台候选仅登记**（Game Boy Pocket / Atari Lynx / CPS-3 / 激光影碟机 LD / 声学耦合器）：仅登记目录 id，不产包、不回填 jsonl。
3. **done 数不变，仍 46+12**（345 轮无新产包）。

## 四、尾部声明

done 数 **46+12** 与总索引 v8（及后续 v9）一致；本卡只登记不分配：不 allocate、不回填 jsonl、不产包。

## 五、红线自查

只改 `D:\work\05\`；未下载 ROM/BIOS/二进制/贴图；done 数与 device_id 以目录 jsonl 实扫为准；零联网。
