# 任务341-R_真跑三台launch链前置检查表更新卡（341-R · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 341-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

复核三台真跑（MAME apple2 / SIMH pdp8 / Stella 2600）launch 链前置条件，更新「用户侧前置检查表」v2（二进制就位 / ROM 就位 / 网络配置无关），确保开馆真跑段的用户准备清单与工程决策链口径一致。

## 二、前置（先读，先确认家族实际文件）

1. `D:\work\01\repo\01\scripts\launch_device.py` —— 先跑 `--help`（`--device <设备id> --dry-run` 决策链干跑）。
2. `D:\work\01\repo\01\scripts\launch_lib.py` —— decision_chain 决策链（二进制就位 → 真实后端 / 未就位 → EMULATOR_BINARY_MISSING，只读）。
3. `D:\work\01\repo\01\scripts\realrun_launch_check.py` —— 先跑 `--help`（免 ROM/零下载三台检查）。
4. `D:\work\01\repo\01\docs\realrun_drill_v3.md` —— 真跑干跑口径。
5. 注意：`launch_apple2.py / launch_pdp8.py / launch_2600.py` 三个文件名在仓内不存在，实际家族为 launch_device.py（对应 `--device apple-ii / pdp8 / atari-2600`）——先读 --help/头部确认后再执行，并在报告「漂移」节注明。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\真跑launch前置检查表_v2.md`（新增 ≥1500 字节；若同目录存在 v1 母本则对齐沿用，否则按本卡口径成文并注明）：
  1. 三台×用户侧前置检查表——mame-apple2（MAME 二进制 `D:\work\01\repo\01\third_party\mame\mame.exe` 或 MAME_BIN；ROM 自备 `third_party\roms\apple2\`）；simh-pdp8（SIMH 二进制 `third_party\simh\pdp8.exe` 或 SIMH_PDP8_BIN；介质自备 `third_party\roms\simh\`）；stella（Stella 二进制 `third_party\stella\stella.exe` 或 STELLA_BIN；卡带自备 `third_party\roms\a2600\`）；各列：槽位/二进制就位/ROM 就位/网络配置无关（本链全本地、无任何联网要求）/判定；
  2. 决策链口径（二进制就位 → 真实后端；未就位 → 直起拒绝/EMULATOR_BINARY_MISSING + doctor 指引；检查表与 decision_chain 同源）；
  3. 声明（01 线不下载、不代编译、不代放置二进制与 ROM）。
- [ ] `D:\work\01\repo\01\docs\TASK-341-R_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\launch_device.py --help` → 贴用法段。
2. 三台决策链干跑：`python D:\work\01\repo\01\scripts\launch_device.py --device apple-ii --dry-run`、`--device pdp8 --dry-run`、`--device atari-2600 --dry-run` → 三行决策链输出 + rc=0。
3. `python D:\work\01\repo\01\scripts\realrun_launch_check.py`（先 --help）→ 贴尾部汇总 + rc=0（免 ROM/零下载）。
4. 自证：贴检查表节选 + 字节数（>1500）。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；01 线任务书不含任何 git 条款。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-341-R_完成报告.md`（500-600 字；必须贴第 四 节每条命令原始日志与退出码；必须写「遗留/未做」段）。
