# done 台账滚动卡 v9（385-P）

> 任务 385-P（05 线）· 完成日期：2026-12-10。
> 性质：**done 台账滚动卡 v9**——对 46+12+转正 2 基线（= content 60 包全齐）做滚动复核，登记 385 轮登记项（研究卡/短卡/定案/候选/普查，均只登记不产包）；**只登记不分配、不改 jsonl、不产包。** v8（3213 字节）原文未动。

## 一、基线复核 46+12+转正 2（沿用 v8，逐台 device_id）

| 前缀 | 台数 | device_id（逐台，2026-12-10 实扫复核） |
|---|---|---|
| G-HC 家用机 | 18 | atari-2600、famicom、sega-md、sfc、sega-saturn、playstation、nintendo-64、sega-dreamcast、playstation-2、gamecube、xbox、xbox-360、wii、playstation-3、wii-u、playstation-4、xbox-one、nintendo-switch |
| G-HH 掌机 | 11 | game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita |
| G-AC 街机 | 17 | space-invaders、asteroids、pac-man、centipede、missile-command、defender、donkey-kong、frogger、tempest、galaga、ms-pac-man、qbert（以上经典名作 12）+ neo-geo-mvs、cps1、cps2、sega-system16、sega-naomi（基板 5） |
| 家电 | 5 | dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv |
| 外设 | 7 | apple-ii-joystick、apple-ii-gamepad、dial-up-modem、crt-monitor、monochrome-monitor、floppy-drive-525、dot-matrix-printer |

> 合计 **58 个目录侧 done** + apple-ii（1977）/apple-iie（1983）转正 2 = **content/ 60 包全齐**（本轮实扫 60 个目录）。转正 2 包目录 id 仍待 01 线回填、不 allocate；385-Q 双向核对另证「非缺件」。

## 二、385 轮登记项（仅登记、不产包）

1. **S351_CrayT3E研究卡 / S352_CM2短卡**（385-D/E）：仅登记，不产包、不 allocate（目录 id 占位 C-SC-0000xx）。
2. **385-F 定案 1 台**（Magnavox Odyssey，**G-HC-000001**）、**385-R 五台候选**（G-HC-000028/000029/000031/000032/000035 + Neo Geo AES G-HC-000040）：仅登记/定案，不产包、不回填 jsonl。
3. **385-B 开源模型普查**：8 台镇馆之宝中 5 台有 A 级可直转模型（MIT）、2 台 B 级备选、1 台（Neo Geo AES）缺口；**只登记清单、未下载任何模型文件**。
4. **done 数不变，仍 46+12+转正 2**（385 轮无新产包）。

## 三、目录 id 勘误登记（六条，385 复核确认）

| 名称 | 前卡所记 | 实扫 id（行号） | 处置 |
|---|---|---|---|
| Namco System 1 | G-AC-000084 | G-AC-000094（游戏机:245） | 380-D 定案按实扫 id；385 复核不变 |
| Konami GX | G-AC-000087 | G-AC-000112（游戏机:263） | 375-D 补正；旧号实为 done 的 Sega Naomi |
| Sega System 24 | G-AC-000088 | G-AC-000082（游戏机:233） | 380-L 回指 |
| 喷墨打印机 | P-PR-000004 | P-PR-000002（家电:150） | 385-O 复核；旧号实为热敏打印机 |
| 电唱机（黑胶） | A-VP-000010 | A-AU-000043/000046/000024（家电:109/112/54） | 385-O 复核（一拆三） |
| LCD 电子游戏机 | G-HH-000006 | 无此条（该 id 实为 G&W Mario Bros） | 待统筹登记或改名 |

> **本轮未改任何 jsonl**：六条错号只存在于卡片文字，目录行本身正确（详见 385-C）；历史原文残留 26 处按「旧版不回改」保留。

## 四、家电影音 researching 条目（第三次登记）

> `家电影音与外设大类_目录_v2.jsonl` 唯一一条 `researching`：**A-VP-000001** VCD 播放机（1994，第 1 行）。380-O 首次补记、385-O 复核、本卡第三次登记，**仍未处置**。不进 done 统计、不影响 60 包基线。建议统筹在「转 planned」与「退档/改名」间二选一，否则每轮都要重复登记。

## 五、尾部声明

done 数 **46+12+转正 2** 与总索引 v17、arcade v13、batch2 v13、apple-ii v13 四处一致；本卡只登记不分配：不 allocate、不回填 jsonl、不产包。

## 六、红线自查

只改 `//LUCTW/work/05/`；未下载 ROM/BIOS/二进制/贴图；done 数以目录 jsonl 实扫为准；未做 git。
