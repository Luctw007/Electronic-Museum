# godot first_boot 手册 v11（docs/godot_first_boot_v11.md · TASK-386-N）

> TASK-386-N 交付。v10（2910 字节）的滚动：吸收 386 轮门禁口径、灯条位序（L1 编码层）结论、doctor 全绿三态与 WMIC 现状。v10 原样保留。

## ① v11 变更段（v10 → v11）

1. **门禁与计数刷新为 386 轮读数**：`verify_all --daily --cache` = **109/109 通过 rc=0**（2026-12-10 统筹实测，本轮唯一次，缓存 `docs/verify_last.json` total 109 / passed 109，03:01:33）；完工包 ready **100**（时点读数，五线并行会变）；doctor **14 项 / 3 阻断**（全为待装二进制）。
2. **灯条位序分层口径（新）**：编码层已固定——16 位 SR 以 mono1 打包，**MSB 在前**，`sr bit15 = 行内最左像素`、`sr bit0 = 最右`，16 位 2 字节、10 fps、`sink=indicator_lamps`；语义层（SR bit ↔ 面板灯号）与键位层仍 **[需核实]**，不得以文档位序当结论。
3. **体检三态稳定可读**：mame `0.289 (mame0289)`、simh 横幅、stella 无输出、gateway 自检 OK；altair / nova / hp2100 三项 MISSING 属用户待装，首验时按其提示路径处理即可。
4. **WMIC 现状**：拦截提示仍在（环境侧黑名单），体检与 `realrun_launch_check` 均能跑完且 FAIL 0，但真跑握手证据仍不完整；不影响启动、灯条与首验四行自检。
5. **缺陷口径**：8 条 closed 6 / open 2，RUN-07（待用户确认）与 RUN-08（06 线现场）继续 open；RUN-08 元数据待补清单见 `docs/DEFECT-RUN-08元数据待补登记_386S.md`，首验若遇到面板/点选异常，先按 RUN-08 病历与 06 线现场档排查。

## ② 首验四行自检（不变）

`startup_check.gd`：目录可读 / meta 可读 / 槽位表可读 / 内容包计数；HUD 逐项 PASS/FAIL，可降级不崩溃。内容包计数**必须实时取** `pkg_registry.discover_packages_full()`，界面侧禁止硬编码 100。gd 符号自检 17 文件 / funcs 186 / signals 8 / MISS 0 / KG 0。

## ③ 首验注意（v11 口径）

- 三台真跑（mame-apple2 / simh-pdp8 / stella）二进制就位、run_status=live；altair / nova / hp2100 三处待用户装二进制（hint 路径与环境变量见 386-H）。
- 灯条首验：按 Esc 退面板后应能见 10 fps 单色灯条帧；若不亮，先查 `third_party\simh\nova` 与 `SIMH_NOVA_BIN`，再看 `indicator_lamps` sink 订阅（属 04 线）。
- 第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）仍预留，首验界面不应出现其入口。
- 完全退出 Godot 再重开（防旧缓冲回写）是每次改后首验的铁律。

## ④ 回滚与对照

- 若首验异常：先回滚 v10 口径的做法是「以本文档为参照反向核对」；代码侧回退仍按 v10 §④ 三处单文件可逆（`emulator_doctor.py` 阈值、`gateway.py` EMULATORS 增补、`slot_loader.canonical`）。
- 与 04 线衔接：灯条订阅、HUD 渲染属 04 线，本文只给后端契约（sink / format / fps）。
- 与 v10 差异仅第 ① 节 5 条与措辞刷新，结构、四行自检、首验铁律不变。
