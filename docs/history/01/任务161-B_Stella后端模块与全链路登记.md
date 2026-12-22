# 任务 161-B（01 线）：Stella（Atari 2600）后端模块与全链路登记

> 编号：TASK-161-B · 所属：01 工程线（网关/引擎/验收/工具）· 与 161-A 并列为本轮两份子任务。
> 这是 v0.1 三件套中「三台真跑」的第三台（Stella / Atari 2600）。

## 任务定位（自包含说明，接棒账号只需读本文件即可执行）

- 项目目标 v0.1 三件套 = ① 黎明厅实机 + 一台可拆解；② MAME apple2 / SIMH pdp8 / Stella 三台真跑；③ 图鉴可用。本任务推进 ② 的第三台。
- 现状：**Stella 完全未登记**——网关 `EMULATORS` 无 `stella` 条目；`slot_loader.BACKEND_TYPE_MODULE["stella"] = None`；无 `slots/emulators/stella/manifest.json`；`emulator_doctor.py` 无对应体检项；无 `licenses/Stella.md`。但 `D:\work\05\repo\content\atari-2600\` 内容包已声明 `runtime.emulator = "stella"`（version 7.0、`media_hint: cartridge`、`bios_required: false`），其 `THIRD_PARTY.md` 引用了 Stella 官网与 GitHub（GPL-2.0）。因此 05 线内容侧已就绪，只差 01 线把槽位与后端登记补齐。
- 本任务：实现 `gw/emulators/stella.py` 后端骨架，并完成四条登记——① 网关 `EMULATORS` 条目；② 槽位 manifest 与 `slot_loader` 映射；③ `emulator_doctor` 体检项；④ `licenses/Stella.md` 许可记录。使 `stella` 成为可被调度链（`slot_loader`/`launch_device`/`emulator_doctor`）发现的第三台真跑槽位。**不下载任何 Stella 二进制或 2600 ROM 卡带**。

## 1. 适用账号

01 线执行账号。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\gw\emulators\base.py` —— `BackendBase` 接口（`on_start/on_input/on_save_state/on_load_state/on_stop` + `emit*`）。
2. `D:\work\01\repo\01\gw\emulators\mame_apple2.py` —— 后端骨架样板（`_find_binary()`、`--check-binary` 自测、命令文件轮询、三级回退 keymap、无二进制 `EMULATOR_BINARY_MISSING` 后 `raise SystemExit(1)`）。
3. `D:\work\01\repo\01\gw\emulators\fake_emulator.py` —— `BackendBase` 完整用法与帧/音频 `emit` 示例。
4. `D:\work\01\repo\01\gw\gateway.py` —— `EMULATORS` 登记表格式（仿 `mame-apple2` 条目为 `stella` 造一条）。
5. `D:\work\01\repo\01\scripts\slot_loader.py` —— `BACKEND_TYPE_MODULE` 映射（`stella` 当前 `None`）。
6. `D:\work\01\repo\01\scripts\emulator_doctor.py` —— `find_mame/find_simh` 与 `run_checks` 结构（照此加 `find_stella` 与体检项，并在 `rom_hints` 补 stella 提示）。
7. `D:\work\01\repo\01\slots\emulators\fake-slot\manifest.json` 与 `D:\work\01\repo\01\slots\README.md` —— manifest 样例与目录契约（`backend_type: stella` 属合法枚举）。
8. `D:\work\01\repo\01\gw\emulators\keys\keymap_atari-2600.json` —— 已存在，但格式为 `mame_field/mame_code`（MAME 语义遗留），供决定是否复用，见第 3 章。
9. `D:\work\05\repo\content\atari-2600\runtime.json` 与 `THIRD_PARTY.md` —— 内容包侧的 `emulator:"stella"`、`input_map`（joystick `axis_x/axis_y/btn0` + keyboard `KEY_*`）、输出 sink（video `rgba8`、audio `pcm16`、led）与 GPL-2.0 来源。
10. `D:\work\01\repo\01\gw\PROTOCOL.md` —— 设备通道协议（§2.2 / §5）。

## 3. 交付物（路径列表）

- [ ] `D:\work\01\repo\01\gw\emulators\stella.py`（新增）——`StellaBackend(BackendBase)`，`name = "stella"`，实现要点：
  - `_find_binary()`：环境变量 `STELLA_BIN` 优先，其次 `third_party/stella/stella(.exe)`。
  - `on_start()`：读取 config（`media`（卡带路径，用户自备）、`sinks`、`frame_w/h`）；二进制缺失 → `emit_error("EMULATOR_BINARY_MISSING", …)` + `emit_state("stopped")` + `raise SystemExit(1)`；否则生成命令文件并 `Popen` 拉起 Stella，读 stdout/stderr。
  - 帧/音频通道骨架：Stella 有帧缓冲（2600 为图形系统），帧通道格式对齐内容包 `rgba8`、音频 `pcm16`——但抓帧与音频直读 API 一律标 `[需核实]`，骨架阶段不落真实帧数据（与 mame_apple2 骨架同等诚实，不做"貌似能跑"的假数据）。
  - 输入：复用三级回退的「查不到 → 字面下发 + 警告」降级骨架；**不得**把 `keymap_atari-2600.json` 的 `mame_field/mame_code` 当 Stella 键码翻译层（那是 MAME 语义遗留）；后端以 `runtime.json.input_map` 的 `map/key`（joystick axis / keyboard KEY_*）为语义参照，具体注入通道标 `[需核实]`。
  - `on_save_state()/on_load_state()/on_stop()`：对齐 mame_apple2 骨架（命令文件写入 + 回执记账 + terminate）。
  - `main(argv)` 与 `--check-binary` 参数：缺失退出码 2、找到退出码 0。
- [ ] `D:\work\01\repo\01\gw\gateway.py`（改）：`EMULATORS` 新增 `"stella"` 条目，含 `desc`、`license`（GPL-2.0，标 `[需核实具体版本]`）、`module: "gw.emulators.stella"`、`binary_env: "STELLA_BIN"`、`binary_hint: third_party/stella/stella`、`keymap: "keys/keymap_atari-2600.json"`。
- [ ] `D:\work\01\repo\01\scripts\slot_loader.py`（改）：`BACKEND_TYPE_MODULE["stella"] = "gw.emulators.stella"`。
- [ ] `D:\work\01\repo\01\slots\emulators\stella\manifest.json`（新增）：`slot_id: "stella"`、`device_class: "console"`、`backend_type: "stella"`、`binary_env: "STELLA_BIN"`、`media_classes: ["cartridge"]`、`license`（GPL-2.0 标需核实），照抄 fake-slot 结构。
- [ ] `D:\work\01\repo\01\scripts\emulator_doctor.py`（改）：新增 `find_stella()`（环境变量 `STELLA_BIN` → `third_party/stella/stella(.exe)`）与体检项 `stella_binary`（MISSING/OK + 版本探测），并在 `rom_hints` 补 `stella: third_party/roms/a2600/（用户自备）`。
- [ ] `D:\work\01\repo\01\licenses\Stella.md`（新增）：清单级许可记录（来源 stella-emu.github.io / github.com/stella-emu/stella，GPL-2.0，二进制位置、集成方式、状态「未安装二进制、后端已登记骨架」），不下载、许可细节标 `[需核实]`。参照 `licenses/SIMH.md` 结构。
- [ ] `D:\work\01\repo\01\docs\TASK-161-B_完成报告.md`（见第 7 章）。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出）

1. 后端自测（预期退出码 2）：
   ```
   python -m gw.emulators.stella --check-binary
   ```
   贴输出与退出码（PowerShell `echo $LASTEXITCODE` 确认 = 2）。
2. 槽位表出现 `stella` 且不再"预留"：
   ```
   python D:\work\01\repo\01\scripts\slot_loader.py --list
   ```
3. 环境体检新增 `stella_binary` 项（预期 `[MISSING] stella_binary …`，不中断）：
   ```
   python D:\work\01\repo\01\scripts\emulator_doctor.py
   ```
4. 门禁回归（保持 37/37 全绿；新增槽位可能令 `slots` 步输出变化，必须仍 rc=0）：
   ```
   python D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
   贴结尾「结果：N/N 通过」一行，并说明 `slots`/`catalog_ref` 步是否有预期内的输出变化。

## 5. 红线

- **不下载** Stella 二进制、任何 2600 ROM/卡带镜像；代码与文档只做路径与环境变量（`STELLA_BIN`、`third_party/stella/stella(.exe)`、介质目录）的清单级引用。
- **不编造史实/参数**：Stella 启动参数、帧/音频直读 API、键码注入通道、GPL-2.0 具体版本，凡无来源一律标 `[需核实]`；现有 `keymap_atari-2600.json` 的 MAME 字段不得被伪装成 Stella 语义。
- **只改 01 线自己的目录**：`D:\work\01\repo\01\gw\`、`scripts\`、`slots\`、`docs\`、`licenses\`；05 线内容包（`D:\work\05\...`）只读不改。
- **禁止低质摘要/占位符产出**：交付物必须真实可导入、可自测，报告贴原始日志证据。
- 不做 git 操作、代理或 PAT/推送（由统筹收口）。

## 6. 积分预算

上限 280 积分（≤300）。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-161-B_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每个命令的原始日志、以及「与任务书的漂移」（如实记录任何未做/需核实项）。若 Stella 帧/音频直读 API 与键码注入通道无法核实，在报告中按第 5 章红线标 `[需核实]` 并转交 05 线/用户后续核对。