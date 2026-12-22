# 任务 161-A（01 线）：SIMH PDP-8 后端模块落地与网关注册

> 编号：TASK-161-A · 所属：01 工程线（网关/引擎/验收/工具）· 与 161-B 并列为本轮两份子任务。
> 这是 v0.1 三件套中「三台真跑」的第二台（MAME apple2 骨架已于 TASK-16A 落地，本任务补 SIMH PDP-8）。

## 任务定位（自包含说明，接棒账号只需读本文件即可执行）

- 项目目标 v0.1 三件套 = ① 黎明厅实机 + 一台可拆解；② MAME apple2 / SIMH pdp8 / Stella 三台真跑；③ 图鉴可用。本任务推进 ② 的第二台。
- 现状：网关 `gw/gateway.py` 的 `EMULATORS` 已登记 `simh-pdp8` 条目（含 `binary_env`/`binary_hint`/`license`），但**没有 `module` 字段**，当前 `start_device{emulator:"simh-pdp8"}` 会收到 `EMULATOR_BACKEND_MISSING`（预留槽位）。槽位装载器 `scripts/slot_loader.py` 的 `BACKEND_TYPE_MODULE["simh"] = None` 同样是预留。已有 `slots/emulators/simh-pdp8/manifest.json`（`backend_type:"simh"`）和 `licenses/SIMH.md`（其「接入任务」清单第 3 条明确要求"新增 `gw/emulators/simh_pdp8.py` 后端"）。
- 本任务：实现 `gw/emulators/simh_pdp8.py` 后端骨架，并把上述两处登记的缺失补上，使 `simh-pdp8` 从「预留槽位」变为「可登记、可被 `--check-binary` 自测」的后端。**不下载任何 SIMH 二进制或 PDP-8 软件镜像**。
- 关键事实（已有结论，来自 `licenses/SIMH.md` 与 `TASK-01`）：SIMH PDP-8 的输出是**终端文本流**（TTY）而非帧缓冲，因此本后端**不产帧**（不伪造 `frame` 事件），只把终端文本流如实转接；画面验证由 fake 后端承担。这一点必须遵守，不得自行"发明"帧格式。

## 1. 适用账号

01 线执行账号。

## 2. 前置（执行前必须逐一读，绝对路径）

1. `D:\work\01\repo\01\gw\emulators\base.py` —— `BackendBase` 接口契约：`emit/emit_state/emit_error/emit_ack/log/run/dispatch`，子类实现 `on_start/on_input/on_save_state/on_load_state/on_stop`。
2. `D:\work\01\repo\01\gw\emulators\mame_apple2.py` —— 后端骨架参照样板：`_find_binary()`、`main()` 的 `--check-binary` 自测（缺失退出码 2、找到退出码 0）、命令文件轮询通道、三级回退 keymap 加载、无二进制时 `EMULATOR_BINARY_MISSING` 后 `raise SystemExit(1)`。
3. `D:\work\01\repo\01\gw\emulators\fake_emulator.py` —— `BackendBase` 完整用法（`on_start` 里 `emit_state("running")`、`on_stop` 里 `emit_state("stopped")`）。
4. `D:\work\01\repo\01\gw\gateway.py` —— 第 50-72 行 `EMULATORS` 登记表（`simh-pdp8` 条目），以及 `_spawn()` 里 `entry.get("module")` 缺省抛 `EMULATOR_BACKEND_MISSING` 的逻辑。
5. `D:\work\01\repo\01\scripts\slot_loader.py` —— 第 30-38 行 `BACKEND_TYPE_MODULE` 映射（`simh` 当前为 `None`）。
6. `D:\work\01\repo\01\licenses\SIMH.md` —— SIMH 集成记录与许可、二进制位置、输出为文本流的结论与「接入任务」清单。
7. `D:\work\01\repo\01\slots\emulators\simh-pdp8\manifest.json` 与 `D:\work\01\repo\01\slots\README.md` —— 槽位契约与「内置兜底与槽位语义一致」原则。
8. `D:\work\01\repo\01\docs\realrun_drill_v2.md` —— §6 已指出 `simh-pdp8` 缺 `module` 的历史缺陷与修复方式，§7 need_verify 口径。
9. `D:\work\01\repo\01\gw\PROTOCOL.md` —— 设备通道协议（§2.2 / §5），理解后端 stdin/stdout 消息格式。

## 3. 交付物（路径列表）

- [ ] `D:\work\01\repo\01\gw\emulators\simh_pdp8.py`（新增）——`SimhPdp8Backend(BackendBase)`，`name = "simh-pdp8"`，实现要点：
  - `_find_binary()`：环境变量 `SIMH_PDP8_BIN` 优先，其次 `third_party/simh/pdp8(.exe)`（与 `emulator_doctor.find_simh` 及网关 `binary_hint` 同口径）。
  - `on_start()`：读取 config（`machine` 默认 `pdp8`、`media`、`sinks`）；二进制缺失 → `emit_error("EMULATOR_BINARY_MISSING", …)` + `emit_state("stopped", reason="binary_missing")` + `raise SystemExit(1)`（对齐 mame_apple2）；否则生成临时启动脚本与命令文件（`tempfile.gettempdir()`），`Popen` 拉起 SIMH 子进程并读 stdout/stderr。
  - 文本流转接：逐行解析 stdout，识别 SIMH 就绪标志（启动横幅/PDP-8 提示符）时 `emit_state("running")`；其余文本行不作 `frame`，只经 stderr 记日志（保留「终端文本流出」的诚实口径，标注 `[需核实]` 具体的就绪标志字符串）。
  - `on_input()`：回显 `input_ack`；把输入写命令文件/注入终端字符（PDP-8 走 TTY 文本注入，非键码表三级回退——本后端不含 keymap 表，与 mame_apple2 区别，写注释说明）。
  - `on_save_state()/on_load_state()`：写命令文件（SIMH `SAVE`/`LOAD` 脚本命令，`[需核实]` 具体命令名与确认回执），骨架先落命令写入 + 时间戳记账。
  - `on_stop()`：写命令文件 stop → `terminate`/`kill` 子进程 → `emit_state("stopped", reason="user")`。
  - `main(argv)` 与 `--check-binary` 参数：缺失退出码 2、找到退出码 0（照抄 mame_apple2 的同名实现风格）。
- [ ] `D:\work\01\repo\01\gw\gateway.py`（改）：`EMULATORS["simh-pdp8"]` 条目补 `"module": "gw.emulators.simh_pdp8"`，其余字段（desc/license/binary_env/binary_hint）不动。
- [ ] `D:\work\01\repo\01\scripts\slot_loader.py`（改）：`BACKEND_TYPE_MODULE["simh"]` 由 `None` 改为 `"gw.emulators.simh_pdp8"`。
- [ ] `D:\work\01\repo\01\licenses\SIMH.md`（改，可选但建议）：把「接入任务」清单第 3 条状态更新为"后端模块已落地（骨架）"，并保持许可 `[需核实]` 标注不变。
- [ ] `D:\work\01\repo\01\docs\TASK-161-A_完成报告.md`（见第 7 章）。

## 4. 验收（必须贴日志——运行下列命令并原样贴输出）

1. 后端自测（预期退出码 2）：
   ```
   python -m gw.emulators.simh_pdp8 --check-binary
   ```
   贴输出与退出码（PowerShell 用 `echo $LASTEXITCODE` 确认 = 2）。
2. 槽位表全绿（`simh-pdp8` 行不再带"（后端模块预留）"）：
   ```
   python D:\work\01\repo\01\scripts\slot_loader.py --list
   ```
3. 门禁回归（保持 37/37 全绿；本任务改动的 gateway.py / slot_loader.py 不得破坏 m0/slots 步）：
   ```
   python D:\work\01\repo\01\scripts\verify_all.py --daily --cache
   ```
   贴结尾「结果：N/N 通过」一行，并说明若 `slots` 步因新增 module 导致输出变化、是否仍 rc=0。
4. 环境体检不炸（可选项，增强证据）：
   ```
   python D:\work\01\repo\01\scripts\emulator_doctor.py
   ```

## 5. 红线

- **不下载** SIMH 二进制、任何 ROM/系统镜像/软件介质；代码与文档里只做路径与环境变量（`SIMH_PDP8_BIN`、`third_party/simh/pdp8(.exe)`）的清单级引用。
- **不编造史实/参数**：SIMH 启动脚本、就绪标志、`SAVE/LOAD` 命令名、许可条款，凡无来源一律写 `[需核实]`，不得凭空填成"可运行成品"。
- **只改 01 线自己的目录**：`D:\work\01\repo\01\gw\`、`scripts\`、`slots\`、`docs\`、`licenses\`；不触碰 02/03/04/05 线任何文件。
- **禁止低质摘要/占位符产出**：交付物必须真实可导入、可自测，报告贴原始日志证据。
- 不做 git 操作、代理或 PAT/推送（由统筹收口）。

## 6. 积分预算

上限 260 积分（≤300）。

## 7. 完成报告路径

写至 `D:\work\01\repo\01\docs\TASK-161-A_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。必须包含：交付物清单、第 4 章每个命令的原始日志、以及「与任务书的漂移」（如实记录任何未做/需核实项）。若 SIMH 就绪标志或 `SAVE/LOAD` 命令名等无法核实，在报告中按第 5 章红线标 `[需核实]` 并转交 05 线/用户后续核对。