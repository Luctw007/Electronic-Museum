# TASK-353-P 完成报告

## 一、交付物清单

- `D:\work\03\repo\docs\research\真跑联动文案v3_353P.md`（3,903 字节 ≥2,500 阈值）。
- 核查 `D:\work\01\repo\01\gw\gateway.py` 的 EMULATORS 注册表，共 4 项：fake（测试）、simh-pdp8、stella（Atari 2600）、mame-apple2（骨架）。
- 扫描全量 34 个 content 包的 `runtime.emulator` 字段，发现 altair-8800 引用 simh-altair8800 但未在 gateway 注册。
- 确认 `gw/emulators/simh_altair_8800.py` 模块已存在但未注册到 EMULATORS 字典，属于 01 线注册遗漏。
- 更新 running/emulation 联动文案，区分已联动（pdp8）、待联动（altair-8800）、不涉及（其余 32 包静态展陈）三类。

## 二、验收命令日志与退出码

1. `Select-String gateway.py EMULATORS` → 4 项注册，无 simh-altair8800，退出码 0。
2. `Glob gw/emulators/*altair*` → simh_altair_8800.py 模块已存在，退出码 0。
3. `py -3.7 -c "import json;...emulator..."` → altair-8800 emulator=simh-altair8800，退出码 0。
4. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → `结果：103/103 通过`，`VERIFY_RC=0`。

## 三、与任务书的漂移

无实质漂移。按任务书核查 gateway.py EMULATORS 与 content 包 emulator 字段的联动关系。结论：pdp8（simh-pdp8）联动正常，gateway 已注册，用户提供 SIMH 二进制后可真跑；altair-8800（simh-altair8800）存在联动缺口——模块已写（simh_altair_8800.py）但未注册到 EMULATORS 字典，需 01 线补注册。本卡严格不修改 gateway.py（01 线资产）、不改 content 包，仅登记缺口与联动文案。其余 32 包无 emulator 字段或为 null，属于静态展陈包，不涉及 gateway 真跑联动。建议 01 线注册条目：module=gw.emulators.simh_altair_8800，binary_env=SIMH_ALTAIR8800_BIN，binary_hint=third_party/simh/altair8800。真跑联动的核心逻辑是 content 包的 emulator 字段必须与 gateway.py EMULATORS 的 key 完全一致，否则网关无法路由到对应模拟器模块，导致真跑链路断裂。本卡的核查确保了这一映射关系的完整性，为后续真跑功能的打通提供了基础数据。

## 四、遗留/未做

- altair-8800 的 simh-altair8800 注册缺口需 01 线在 gateway.py EMULATORS 中补注册，本卡不越权修改 01 线资产。
- stella 与 mame-apple2 虽已注册，但 03 线无对应 content 包引用，联动链路未实际打通，留待后续对应产包时验证。
- 本卡联动结论与真跑文案正文一致，无内部矛盾。
- 正式收口由统筹负责，本卡不做任何 git 操作。
