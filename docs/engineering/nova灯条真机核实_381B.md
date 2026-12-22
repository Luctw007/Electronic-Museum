# nova 灯条真机核实 381B（docs/nova灯条真机核实_381B.md · TASK-381-B）

> TASK-381-B 交付。376-C 的滚动：核实 376-C 补齐的 simh-nova 后端注入与灯条数据，登记真机/仿真下灯条反馈是否闭合；不闭合则归因（01 线代码 vs 待用户装二进制）。

## ① 核实项与实测

| 核实项 | 命令/探针 | 实测结果 | 判定 |
|---|---|---|---|
| 灯条 mono1 编码 | `python -m gw.emulators.simh_nova --selftest` | sr=0x0000 → `0000`；0x0001 → `0001`；0x8000 → `8000`，各 2 字节 | 通过 |
| stdin 真注入 | 同上 | 写=True 回读='PROBE' rc=0 | 通过 |
| 无进程回落 | 同上 | `_inject_text → False`（期望 False） | 通过 |
| EMULATORS 注册 | `python -c "import gw.gateway as g; print(sorted(g.EMULATORS))"` | 7 条：fake / mame-apple2 / simh-altair-8800 / simh-hp2100 / simh-nova / simh-pdp8 / stella | 通过 |
| 槽位可启动性 | `scripts/emulator_doctor.py` | `[INFO] slot:simh-nova` 判 MISSING（`third_party\simh\nova` 缺二进制，`SIMH_NOVA_BIN` 未设） | 未闭合 |

```
$ python -m gw.emulators.simh_nova --selftest
lamp mono1 bytes=2：sr=0x0000 0000 / sr=0x0001 0001 / sr=0x8000 8000
stdin 注入：写=True 回读='PROBE' rc=0
无进程回落：_inject_text → False（期望 False）
SELFTEST PASS

$ python scripts/emulator_doctor.py | grep nova
[MISSING] slot:simh-nova     third_party\simh\nova
```

## ② 契约对齐（runtime.json ↔ 后端）

- 03 线 `content/data-general-nova/runtime.json` 声明两条 output_sinks：`indicator_lamps_0`（surface=indicator_lamps，format=mono1）与 `terminal_0`（surface=terminal，format=text）。
- 后端 `simh_nova.py`：`LAMP_COUNT=16`、`LAMP_FPS=10.0`，帧字段 `sink=indicator_lamps`、`format=mono1`、`codec=raw`，与 sink 声明一致；terminal 主画面不产帧，沿用 pdp8 母本的"文本流机器"口径，不冒充 CRT。

## ③ 结论：灯条反馈未闭合，归因"待用户装二进制"

代码侧三项（编码/注入/注册）全部自证通过，链路只差"进程真的被拉起"这一环：nova 二进制与系统盘由用户自备，本轮仍 MISSING，故真机对灯无法执行。归因为 **待用户装二进制（H 卡台账第 2 行）**，非 01 线代码缺口。灯条的 SR 位序与面板键位语义标 **[需核实]**，须在二进制就位后与实机面板对照一次才可销项。

## ④ 与 376-C 对照

376-C 记录 `--selftest` 三断言 PASS、端到端 0.7s 得 7 帧；本轮复跑命令一致、输出一致，无回归；EMULATORS 仍 7 条、灯条帧仍复用既有 `frame` 事件（不新增事件类型，见 381-F 未登记 0）。
