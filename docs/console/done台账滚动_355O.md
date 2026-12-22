# done 台账滚动卡 v3（355-O）

> 任务 355-O（05 线）· 完成日期：2026-12-06。
> 性质：**done 台账滚动卡 v3**——对 46+12+转正 2 基线（= content 60 包全齐）做滚动复核，登记 355 轮登记项（研究卡/短卡/定案/候选，均只登记不产包）；**只登记不分配、不改 jsonl、不产包**。

## 一、基线复核 46+12+转正 2（沿用 v2，逐台 device_id）

| 前缀 | 台数 | device_id（逐台） |
|---|---|---|
| G-HC 家用机 | 18 | atari-2600、famicom、sega-md、sfc、sega-saturn、playstation、nintendo-64、sega-dreamcast、playstation-2、gamecube、xbox、xbox-360、wii、playstation-3、wii-u、playstation-4、xbox-one、nintendo-switch |
| G-HH 掌机 | 11 | game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita |
| G-AC 街机 | 17 | space-invaders-arcade、asteroids-arcade、pac-man-arcade、centipede-arcade、missile-command-arcade、defender-arcade、donkey-kong-arcade、frogger-arcade、tempest-arcade、galaga-arcade、ms-pac-man-arcade、qbert-arcade、neo-geo-mvs、cps1、cps2、sega-system16、sega-naomi |
| 家电 | 5 | dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv |
| 外设 | 7 | apple-ii-joystick、apple-ii-gamepad、dial-up-modem、crt-monitor、monochrome-monitor、floppy-drive-525、dot-matrix-printer |

> 转正 2 包另记：apple-ii（1977）、apple-iie（1983），目录 id 待统筹回填、不 allocate；= content 60 包全齐。

## 二、355 轮登记项（仅登记、不产包）

1. **S339_NECPC8001研究卡**、**S340_SGIIndigo2短卡**：仅登记，不产包、不 allocate（目录 id 占位 C-PC/C-WS-0000xx）。
2. **355-D 定案 1 台**（Game Boy Light）、**355-Q 五台候选**：仅登记/定案，不产包、不回填 jsonl。
3. **done 数不变，仍 46+12+转正 2**（355 轮无新产包）。

## 三、尾部声明

done 数 **46+12+转正 2** 与总索引 v11 一致；本卡只登记不分配：不 allocate、不回填 jsonl、不产包。

## 四、红线自查

只改 `D:\work\05\`；未下载 ROM/BIOS/二进制/贴图；done 数以目录 jsonl 实扫为准；零联网。
