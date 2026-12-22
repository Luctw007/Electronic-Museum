# simh-nova 后端注入与灯条数据补齐（docs/simh_nova注入灯条补齐_376C.md · TASK-376-C）

> TASK-376-C 交付。补齐 373-P 登记的 simh-nova 缺口：注册与运行时 8 项已齐，**输入注入通道**与**灯条数据**两项缺失。

## ① 缺口分析（改前）

- `content/data-general-nova/runtime.json` 声明 `output_sinks`：`indicator_lamps_0`（surface=indicator_lamps，format=mono1）与 `terminal_0`（text）；但 `simh_nova.py` 注释明写「**不产帧**」——灯条 surface 无任何帧落地，前端拿不到数据。
- `on_input` 只把事件写入命令文件；`Popen` 未开 `stdin=PIPE`，模拟器进程根本读不到命令文件 → 注入是"记账"而非"送达"。

## ② 最小落地（1 文件：gw/emulators/simh_nova.py）

1. **注入通道**：`Popen` 补 `stdin=subprocess.PIPE`；`on_input` 先按 `TTY_TEXT_MAP` 取 TTY 文本直写进程 stdin（`_inject_text`），失败或无进程则回落命令文件，并在命令记录里标 `injected=stdin|cmdfile`。文本映射未列出的键（如面板专用键）不猜键位，仅记账 + 标 `[需核实]`。
2. **灯条数据**：新增 `encode_mono1_lamp_frame()`（16 位 SR → mono1 位图，MSB 打包，2 字节）+ `_lamp_loop`（10 fps）+ `_emit_lamp_frame`（`sink=indicator_lamps`、`format=mono1`、`width=16`、`height=1`、`codec=raw`）；输入事件经 `_set_sr_bit` 记 SR 并即时补发一帧。`on_stop` 置 `_lamp_stop` 停线程。
3. **自测入口**：新增 `--selftest`（灯条编码 + stdin 注入 + 无进程回落三断言，**不依赖 SIMH 二进制、零下载**）。

## ③ 实测证据

```
lamp mono1 bytes=2：sr=0x0000 0000 / sr=0x0001 0001 / sr=0x8000 8000
stdin 注入：写=True 回读='PROBE' rc=0
无进程回落：_inject_text → False（期望 False）
SELFTEST PASS
```

端到端探针（以 python 子进程替代模拟器，仅验证通道与灯条，不涉及 ROM）：

```
[simh-nova] 灯条线程启动：16 位 mono1 / 10.0 fps（surface=indicator_lamps）
事件统计: {'frame': 7, 'input_ack': 1, 'state': 1}
帧数: 7  灯条 id: 7  stop 后新增: 0        # 0.7s ≈ 10fps，stop 即停
末帧字段: sink=indicator_lamps format=mono1 w=16 h=1 codec=raw data=0008
解码 bit3 置位: True                        # KEY_3 按下 → SR bit3
注入计数: stdin=1 回落=0
```

## ④ 口径与遗留

- 灯条语义 `[需核实]`：真机 SR 位图/面板键位以 Open SIMH Nova 发行版输出与手册为准，骨架按输入事件记账（非数字键仅翻转最高位作可见反馈），不臆造真机灯序。
- 主画面仍不产帧（Nova 为终端文本流机器，符合 pdp8 母本口径）；灯条是独立 sink，不冒充 CRT。
- 二进制未装（待用户），真跑联调待 376-I 的待装项就位后进行。
