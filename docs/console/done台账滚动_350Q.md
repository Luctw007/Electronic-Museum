# done 台账滚动卡 v2（350-Q）

> 任务 350-Q（05 线）· 完成日期：2026-12-06。
> 性质：**done 台账滚动卡 v2**——46+12 基线复核 + apple-ii/apple-iie 转正登记 + 350 轮登记项（研究卡/候选只登记不产包）；**只增不改、只登记不分配**。

## 一、基线复核 46+12（对照 345-N，逐台 device_id）

| 前缀 | 台数 | device_id（逐台） |
|---|---|---|
| G-HC 家用机 | 18 | atari-2600、famicom、sega-md、sfc、sega-saturn、playstation、nintendo-64、sega-dreamcast、playstation-2、gamecube、xbox、xbox-360、wii、playstation-3、wii-u、playstation-4、xbox-one、nintendo-switch |
| G-HH 掌机 | 11 | game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita |
| G-AC 街机 | 17 | space-invaders-arcade、asteroids-arcade、pac-man-arcade、centipede-arcade、missile-command-arcade、defender-arcade、donkey-kong-arcade、frogger-arcade、tempest-arcade、galaga-arcade、ms-pac-man-arcade、qbert-arcade、neo-geo-mvs、cps1、cps2、sega-system16、sega-naomi |
| 家电 | 5 | dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv |
| 外设 | 7 | apple-ii-joystick、apple-ii-gamepad、dial-up-modem、crt-monitor、monochrome-monitor、floppy-drive-525、dot-matrix-printer |

## 二、apple-ii / apple-iie 转正登记（+2）

| 包 | 年代 | 转正 | 说明 |
|---|---|---|---|
| apple-ii | 1977 | ✅（350-B 补 encyclopedia.md，validate FAIL 0） | 归属 05 线，目录 id 待统筹回填、不 allocate |
| apple-iie | 1983 | ✅（350-C 复核补齐 encyclopedia.md，validate FAIL 0） | 归属 05 线，目录 id 待统筹回填、不 allocate |

> 转正后 content 实测 **60 包全齐**（46+12 游戏机家电口径 + 2 计算机类转正包）。

## 三、350 轮登记项（仅登记、不产包）

1. **S279_MacintoshII研究卡**、**S280_中华学习机短卡**：仅登记，不产包、不 allocate（目录 id 占位 C-PC-0000xx）。
2. **350-F 定案 1 台**（Game Boy Pocket）、**350-S 五台候选**：仅登记/定案，不产包、不回填 jsonl。
3. **done 数不变，仍 46+12**（游戏机家电口径）+ 转正 2 包另记。

## 四、尾部声明

done 数 **46+12 + 转正 2 包** 与总索引 v10 一致；本卡只登记不分配：不 allocate、不回填 jsonl、不产包。

## 五、红线自查

只改 `D:\work\05\`；未下载 ROM/BIOS/二进制/贴图；done 数与 device_id 以目录 jsonl 实扫为准；零联网。
