# done 台账滚动卡 v11（395-P）

> 任务 395-P（05 游戏机线）· 395 轮 · 完成日期：2026-12-10。
> 上游母本：`done台账滚动_390P.md`（4,763 字节，v10）。
> 性质：**done 台账滚动卡 v11**——对 46+12+转正 2 基线（= content 60 包全齐）做滚动复核，登记 395 轮全部登记项（S 卡 / 短卡 / 定案 / 候选 / 下载验证 / 索引滚动，均只登记不产包）；**只登记不分配、不改 jsonl、不产包。** v10 原文未动。
> 许可：MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。

## 一、基线复核 46+12+转正 2（沿用 v10，逐台 device_id）

| 前缀 | 台数 | device_id（2026-12-10 实扫复核） |
|---|---|---|
| G-HC 家用机 | 18 | atari-2600、famicom、sega-md、sfc、sega-saturn、playstation、nintendo-64、sega-dreamcast、playstation-2、gamecube、xbox、xbox-360、wii、playstation-3、wii-u、playstation-4、xbox-one、nintendo-switch |
| G-HH 掌机 | 11 | game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita |
| G-AC 街机 | 17 | space-invaders、asteroids、pac-man、centipede、missile-command、defender、donkey-kong、frogger、tempest、galaga、ms-pac-man、qbert（经典名作 12）+ neo-geo-mvs、cps1、cps2、sega-system16、sega-naomi（基板 5） |
| 家电 | 5 | dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv |
| 外设 | 7 | apple-ii-joystick、apple-ii-gamepad、dial-up-modem、crt-monitor、monochrome-monitor、floppy-drive-525、dot-matrix-printer |

> 合计 **58 个目录侧 done** + apple-ii（1977）/ apple-iie（1983）转正 2 = **content/ 60 包全齐**（本轮实扫 60 个目录）。转正 2 包目录 id 仍待 01 线回填、不 allocate；395-Q 双向核对另证「非缺件」。

## 二、395 轮登记项（仅登记、不产包，零产包）

| # | 登记项 | 卡 | 目录 id（实扫） | 定案 / 候选 / 登记 | 产包 |
|---|---|---|---|---|---|
| 1 | S355 RCA Studio II 研究卡 | 395-E | G-HC-000005（:5） | 研究卡登记 | 否 |
| 2 | S356 Bally Astrocade 短卡 | 395-F | G-HC-000007（:7） | 短卡登记 | 否 |
| 3 | **Sega Master System 定案** | 395-G | **G-HC-000031（:31）** | **定案（首次）** | 否（只定排班首选） |
| 4 | 395 批次 5 台候选 | 395-R | G-HC-000009 / 000030 / 000021 / 000049 / 000050 | 候选登记 | 否 |
| 5 | 开源模型下载验证 | 395-B | 模型 ≠ 目录条目 | 外部资材验证（不增条目） | 否（模型不进 content） |
| 6 | 索引与台账滚动 | 395-H/I/J/K/L/M/P/Q/S | — | 纯文档 | 否 |

> **done 数不变，仍 46+12+转正 2 = 60 包**（395 轮无新产包）。

## 三、定案/候选登记变化（相对 v10，本轮变化）

| 项 | v10（390 轮末） | v11（395 轮末） | 变化 |
|---|---|---|---|
| 已定案待 01 线登记 | Channel F（G-HC-000004）1 台 | Channel F + **Sega Master System（G-HC-000031）** = **2 台积压** | **+1（积压扩大）** |
| 候选池（去重后） | 13 台（380-Q 余 4 / 385-R 5 / 390-R 5，减重复 1） | **18 台**（13 + 395-R 净增 5，385-R 出列 SMS 后余 3 → 13 口径不变） | **+5** |
| 研究卡 / 短卡登记 | S353 / S354 | + S355 / S356 = 4 台 | **+2** |
| 产包 | 60 | 60 | **0** |
| 转正包待回填 | 2（apple-ii / apple-iie） | 2 | 0 |

> **风险信号**：定案积压从 1 台变 2 台、候选池从 13 台变 18 台，而 395 轮产包为 0——「登记侧持续增长、产包侧零产出」已连续两轮。

## 四、家电影音 researching 条目（第五次登记）

> `家电影音与外设大类_目录_v2.jsonl` 唯一一条 `researching`：**A-VP-000001** VCD 播放机（1994，第 1 行）。380-O 首次补记、385-O/P、390-J/P 复核，**395-J/P 为第五次登记，仍未处置**。不进 done 统计、不影响 60 包基线。**本线建议**：统筹在「转 planned」与「退档/改名」间二选一，否则每轮重复登记。

## 五、本轮目录实扫（每卡重扫值）

游戏机与手持 **401 行**（done 46 / planned 355、重复 id 0）；家电影音与外设 **351 行**（done 12 / planned 338 / researching 1）；`content/` **60 个包目录** —— 与 390 基线**零漂移**。
门禁 **110/110 通过、rc=0**（统筹实测 2026-12-10、本轮唯一一次），本线不运行 verify_all。

## 六、尾部声明与红线

done 数 **46+12+转正 2** 与总索引 v19、arcade v15、batch2 52 号 v15、apple-ii 53 号 v15 四处一致；本卡只登记不分配：不 allocate、不回填 jsonl、不产包。
只改 `//LUCTW/work/05/`；未下载 ROM/BIOS/二进制/贴图（395-B 只下载 MIT 许可的 3D 几何文件，属模型非 ROM）；done 数以目录 jsonl 实扫为准；未做 git。

## 七、遗留与下轮复测项

1. **定案积压 2 台 + 候选池 18 台**：建议 396 轮开门卡先处理「两步流程卡点」，否则台账会继续累积。
2. A-VP-000001 第五次登记，仍未处置。
3. 若 396 轮仍 0 产包，本台账须新增「连续三轮回写」提示列。
