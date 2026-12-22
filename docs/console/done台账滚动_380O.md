# done 台账滚动卡 v8（380-O）

> 任务 380-O（05 线）· 完成日期：2026-12-09。
> 性质：**done 台账滚动卡 v8**——对 46+12+转正 2 基线（= content 60 包全齐）做滚动复核，登记 380 轮登记项（研究卡/短卡/定案/候选，均只登记不产包）；**只登记不分配、不改 jsonl、不产包**。

## 一、基线复核 46+12+转正 2（沿用 v7，逐台 device_id）

| 前缀 | 台数 | device_id（逐台） |
|---|---|---|
| G-HC 家用机 | 18 | atari-2600、famicom、sega-md、sfc、sega-saturn、playstation、nintendo-64、sega-dreamcast、playstation-2、gamecube、xbox、xbox-360、wii、playstation-3、wii-u、playstation-4、xbox-one、nintendo-switch |
| G-HH 掌机 | 11 | game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita |
| G-AC 街机 | 17 | space-invaders-arcade、asteroids-arcade、pac-man-arcade、centipede-arcade、missile-command-arcade、defender-arcade、donkey-kong-arcade、frogger-arcade、tempest-arcade、galaga-arcade、ms-pac-man-arcade、qbert-arcade、neo-geo-mvs、cps1、cps2、sega-system16、sega-naomi |
| 家电 | 5 | dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv |
| 外设 | 7 | apple-ii-joystick、apple-ii-gamepad、dial-up-modem、crt-monitor、monochrome-monitor、floppy-drive-525、dot-matrix-printer |

> 转正 2 包另记：apple-ii（1977）、apple-iie（1983），目录 id 待统筹回填、不 allocate；= content 60 包全齐（本轮 `content/` 实扫 60 个目录）。

## 二、380 轮登记项（仅登记、不产包）

1. **S349_Amiga3000研究卡**、**S350_Atari1040ST短卡**：仅登记，不产包、不 allocate（目录 id 占位 C-PC-0000xx）。
2. **380-D 定案 1 台**（Namco System 1，G-AC-000094）、**380-Q 五台候选**（G-HC-000001/000004/000011/000013/000015）：仅登记/定案，不产包、不回填 jsonl。
3. **done 数不变，仍 46+12+转正 2**（380 轮无新产包）。

## 三、目录 id 勘误登记（本轮新增）

| 名称 | 前卡所记 | 实扫 id | 处置 |
|---|---|---|---|
| Namco System 1 | G-AC-000084 | G-AC-000094 | 380-D 按实扫 id 定案 |
| Konami GX | G-AC-000087 | G-AC-000112 | 375-D 定案补正，不改台账 |
| Sega System 24 | G-AC-000088 | G-AC-000082 | 380-L 回指 |
| 喷墨打印机 | P-PR-000004 | P-PR-000002 | 待下轮取号 |
| 电唱机（黑胶） | A-VP-000010 | A-AU-000043/000046/000024 | 380-M 回指 |
| LCD 电子游戏机 | G-HH-000006 | 无此条 | 待统筹登记 |

## 四、家电影音目录 researching 条目登记（本轮新增）

> `家电影音与外设大类_目录_v2.jsonl` 实扫存在 **1 条 `researching`**（A-VP-000001 VCD 播放机，1994）。该条不进 done 统计、不影响 60 包基线，此前各轮台账只记 done/planned 两态，本轮补记以免下轮误判为新增。

## 五、尾部声明

done 数 **46+12+转正 2** 与总索引 v16 一致；本卡只登记不分配：不 allocate、不回填 jsonl、不产包。

## 六、红线自查

只改 `D:\work\05\`；未下载 ROM/BIOS/二进制/贴图；done 数以目录 jsonl 实扫为准；零联网。
