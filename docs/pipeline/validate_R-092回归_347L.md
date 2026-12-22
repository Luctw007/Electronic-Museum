# validate R-092 回归复核卡 347L（全量回归 + 两类合法形态 + 反例自测）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-347-L（02 线）。定位：在 347-E media:none 语义定稿、347-F 规范定稿后，对 R-092 断言做全量回归。**只读回归复核，不改 validate.py 判定逻辑。**

---

## 一、media:none 包全量清单（实测 27 个）

以目录扫 `media_hint=none` 实测为准，逐包判定形态与 R-092 结论：

| 形态 | 包 | 数量 | R-092 结论 |
|---|---|---|---|
| 静态 none | edvac/eniac/apple-ii-gamepad/apple-ii-joystick/asteroids-arcade/cd-player/centipede-arcade/crt-monitor/crt-tv/defender-arcade/dial-up-modem/donkey-kong-arcade/dot-matrix-printer/dvd-player/frogger-arcade/galaga-arcade/game-and-watch/missile-command-arcade/monochrome-monitor/ms-pac-man-arcade/pac-man-arcade/qbert-arcade/space-invaders-arcade/tempest-arcade/vhs-vcr/walkman-tpsl2 | 26 | 全 PASS |
| 专用后端 | manchester-baby（emulator=davidpsharp-baby） | 1 | PASS |

**合计 27 个 media:none 包，R-092 全 PASS。**

## 二、两类合法形态回归

- dial-up-modem（emulator=none 静态）：`PASS R-092 media:none 声明字段完备`，FAIL 0。
- manchester-baby（emulator=davidpsharp-baby 专用后端）：`PASS R-092 media:none 声明字段完备`，FAIL 0。

## 三、非 none 包零影响回归

抽验 game-gear（media_hint=cartridge）：R-092 输出行数 **0**（零影响），FAIL 0。

## 四、反例自测（临时目录破坏法）

- 破坏 `emulator=null` → `FAIL R-092 media:none 声明字段缺失/冲突：emulator 未声明…`（命中 FAIL）。
- 破坏 `bios_required=true` → `FAIL R-092 media:none 声明字段缺失/冲突：bios_required=True（应为 false）`（命中 FAIL）。
- 临时目录落在系统 temp，未留在 02 仓库。

## 五、结论

R-092 全量回归全绿，与 347-E 定稿条文一致（emulator 显式声明 + bios_required=false + bios_guide_url=null）。

## 六、红线自查

未改 validate.py 判定逻辑、未改 schema、未修改 03/05 线包文件（只读校验）；只改 02 目录。
