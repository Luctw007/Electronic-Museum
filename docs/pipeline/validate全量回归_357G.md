# validate 全量回归复核卡 357G（media:none 全量 + 门禁全绿）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-357-G（02 线）。定位：在 357-E 回填清单产出、357-F firmware_refs 收尾复核后，对 validate 做全量回归。**只读回归复核，不改 validate.py 判定逻辑、不改任何内容包。**

---

## 一、media:none 包全量清单（实测 27 个）

| 形态 | 包 | 数量 | R-092 |
|---|---|---|---|
| 静态 none | apple-ii-gamepad / apple-ii-joystick / asteroids-arcade / cd-player / centipede-arcade / crt-monitor / crt-tv / defender-arcade / dial-up-modem / donkey-kong-arcade / dot-matrix-printer / dvd-player / edvac / eniac / frogger-arcade / galaga-arcade / game-and-watch / missile-command-arcade / monochrome-monitor / ms-pac-man-arcade / pac-man-arcade / qbert-arcade / space-invaders-arcade / tempest-arcade / vhs-vcr / walkman-tpsl2 | 26 | 全 PASS |
| 专用后端 | manchester-baby（emulator=davidpsharp-baby） | 1 | PASS |

**合计 27 个 media:none 包，R-092 全 PASS，与 352-G 数量一致（352 后无新 none 包）。**

## 二、抽样回归（本轮实测）

| 样本 | 结果 |
|---|---|
| amstrad-cpc464（第四批首包，非 none） | 总计 66 条：PASS 66，FAIL 0 |
| manchester-baby（专用后端 none） | 总计 129 条：PASS 129，FAIL 0（含 R-092 PASS） |
| 非 none 包零影响 | R-092 输出行 0（零影响），FAIL 0 |

## 三、全量门禁回归

`verify_all.py --daily --cache` → **94 内容包 + 9 非包步 = 103 步全绿（103/103 通过，RC=0）**；
末行「结果：103/103 通过」，与 357-A 基线一致。

## 四、回归结论

validate 全量回归全绿，media:none 语义（347-E 定稿）与 firmware_refs 可选字段（357-F）均无回归；
94 包 spec_version=0.2 兼容保持。

## 五、红线自查

未改 validate.py 判定逻辑、未改 schema、未修改 03/05 线包文件（只读校验）；临时文件不落 02 仓库；只改 02 目录。
