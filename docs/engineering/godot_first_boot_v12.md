# godot first_boot 手册 v12（docs/godot_first_boot_v12.md · 391-N · 工程线）

> 任务号：391-N｜线：01 工程线｜轮次：391 轮｜日期：2026-12-10
> 上游母本：`docs/godot_first_boot_v11.md`（3136 字节）
> 许可：本文档随《箱庭电子博物馆》项目以 MIT 许可发布（Copyright © 2026 箱庭电子博物馆项目作者）

## ① v11 → v12 变更段

| # | 变更 | v11 | v12 |
|---|---|---|---|
| 1 | 全量门禁基线 | 109/109（03:01:33） | **110/110**（2026-12-10 18:50:19，统筹实测、本轮唯一一次，缓存 `docs/verify_last.json`） |
| 2 | 内容包 ready | 100 | **101**（时点读数，五线并行会变；界面禁止硬编码） |
| 3 | mame 探测 | 「381-S 阈值 45s 后版本可读 `0.289`」 | **45s 阈值在本环境探测失败**；直测 `mame.exe -version` 需 117~129s，置 `DCM_MAME_PROBE_TIMEOUT=180` 后稳定读到 `0.289 (mame0289)` |
| 4 | doctor 形态 | 14 项 / 3 阻断 | 14 项 / 3 阻断（同），新增耗时口径：默认阈值全跑 3m18s，180s 阈值全跑 4m14s |
| 5 | 灯条口径 | L1 编码层固定（MSB 在前） | 同，参数逐行锚定源码（`simh_nova.py:43-45` 16 位 / 10 fps；`:153-166` `width=16,height=1,format=mono1,sink=indicator_lamps`）；L2/L3 仍 **[需核实]** |
| 6 | 缺陷口径 | 8 条 closed 6 / open 2 | 同，零漂移；RUN-08 四列缺 3 列的成因已只读实证（H1 无全角括号、状态行非引用块），改法仍归 06 线 |
| 7 | 绝对路径 | 72 个代码文件命中 0 | **87 个**（.py 70 + .gd 17）命中 **0**；`D:/work` 与 `D:\work` 均 0 |
| 8 | WMIC | 拦截提示仍在 | 同，维持注记不闭环（391-Q） |

## ② 首验四行自检（不变）

`startup_check.gd`（funcs=7）：① 目录可读 → ② meta 可读 → ③ 槽位表可读 → ④ 内容包计数。HUD 逐项 PASS/FAIL，**可降级不崩溃**。

- 内容包计数**必须实时取** `pkg_registry.discover_packages_full()`，界面侧禁止写死 101。
- gd 符号自检本轮实测：17 文件 / funcs 186 / signals 8 / MISS 0 / KG 0 / FAIL 0。

## ③ 首验三台真跑与待装（v12 口径）

| 设备 | 槽位 | 状态 | 首验注意 |
|---|---|---|---|
| apple-ii | mame-apple2 | live | 版本探测需 ≥180s 阈值（见 ①-3）；二进制 316431360 字节在共享盘 |
| pdp8 | simh-pdp8 | live | SIMH 横幅正常，单次探测约 29s |
| atari-2600 | stella | live | Stella 不打印版本，`（无输出）` 属正常 |
| altair-8800 | simh-altair-8800 | dry-run → MISSING | 待用户放 `third_party\simh\altair8800` 或设 `SIMH_ALTAIR_BIN` |
| data-general-nova | simh-nova | dry-run → MISSING | 待用户放 `third_party\simh\nova` 或设 `SIMH_NOVA_BIN` |
| hp-2100 | simh-hp2100 | dry-run → MISSING | 待用户放 `third_party/simh/hp2100` 或设 `SIMH_HP2100_BIN` |

- 灯条首验：按 Esc 退面板后应能见 10 fps 单色灯条帧；不亮先查二进制与环境变量，再看 `indicator_lamps` sink 订阅（属 04 线）。
- 第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）仍预留，首验界面不应出现其入口。

## ④ 首验铁律（不变）

1. 完全退出 Godot 再重开（防旧缓冲回写）——每次改后首验的第一条。
2. 首验前先跑 `python scripts/emulator_doctor.py` 看三态；mame 项先置 `DCM_MAME_PROBE_TIMEOUT=180`，否则会看到"探测失败"而误判二进制损坏。
3. 首验若遇面板/点选异常，先按 `DEFECT-RUN-08` 病历与 06 线现场档排查（该条仍 open）。

## ⑤ 回滚与对照

- 回滚 v11 口径的做法：以本文档 ① 表逐行反向核对（数字回到 109/109、ready 100、mame「可读」表述）。
- 代码侧回退仍是三处单文件可逆：`emulator_doctor.py` 阈值（`MAME_PROBE_TIMEOUT` / `DCM_MAME_PROBE_TIMEOUT`）、`gateway.py` EMULATORS 增补、`slot_loader.canonical`。
- 与 04 线衔接：灯条订阅、HUD 渲染属 04 线，本文只给后端契约（sink / format / fps）。
- 与 v11 差异仅 ① 表 8 条与措辞刷新；②③④ 结构与铁律不变。v11 原样保留。

## 遗留与下轮复测项

1. mame 探测阈值默认值是否上调（45 → 180）：属代码改动，需单开卡；当前以环境变量方式规避。
2. L2/L3 灯条位序仍 [需核实]，待用户提供面板照片/手册原文（391-B）。
3. 三处待装二进制、第三批四台点头与许可：均用户侧（391-H / 391-I）。
4. 首验实机截图证据仍缺（需 Godot 运行），属 04/06 线取证范围。
