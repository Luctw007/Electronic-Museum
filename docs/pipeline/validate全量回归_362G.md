# validate 全量回归复核卡 362G（95 包 + 门禁 104/104）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-362-G（02 线）。定位：在 362-E 维度指引、362-F firmware_refs 复核后，对 validate 做全量回归。**只读回归复核，不改 validate.py 判定逻辑、不改任何内容包。**

---

## 一、media:none 包全量（实测 27 个）

形态与 357-G 一致：26 个静态 none（edvac / eniac / crt-tv / crt-monitor / monochrome-monitor / vhs-vcr / cd-player /
dvd-player / walkman-tpsl2 / dial-up-modem / dot-matrix-printer / game-and-watch / apple-ii-gamepad / apple-ii-joystick /
asteroids-arcade / centipede-arcade / defender-arcade / donkey-kong-arcade / frogger-arcade / galaga-arcade /
missile-command-arcade / ms-pac-man-arcade / pac-man-arcade / qbert-arcade / space-invaders-arcade / tempest-arcade）
+ 1 个专用后端（manchester-baby），R-092 全 PASS。

> Atari 800 非 none 包，不进入 R-092 清单。

## 二、抽样回归（本轮实测）

| 样本 | 结果 |
|---|---|
| atari-800（新增包） | 总计 78 条：PASS 78，FAIL 0 |
| atari-400（并行新增包） | 总计 78 条：PASS 78，FAIL 0 |
| amstrad-cpc464（第四批首包） | 总计 66 条：PASS 66，FAIL 0 |
| manchester-baby（专用后端 none） | 总计 129 条：PASS 129，FAIL 0（含 R-092 PASS） |

## 三、全量门禁回归

`verify_all.py --daily --cache` 终检 → **96 内容包 + 9 非包步 = 105 步全绿（105/105 通过，RC=0）**。

> 时序差说明：终检首次运行恰逢 atari-400 正在落盘（103/104），包完成后复跑稳定为 105/105；
> 该包为 363 线并行产出，非 02 线改动。

## 四、回归结论

validate 全量回归全绿；media:none 与 firmware_refs 口径无回归；95 包 spec_version=0.2 兼容保持。

## 五、红线自查

未改 validate.py 判定逻辑、未改 schema、未修改 03/05 线包文件（只读校验）；临时文件不落 02 仓库；只改 02 目录。
