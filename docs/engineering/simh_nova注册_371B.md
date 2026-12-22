# simh-nova 注册 371B（docs/simh_nova注册_371B.md · TASK-371-B）

> TASK-371-B 交付。落地 368-T 新遗留：补注册 simh-nova 并统一 altair key，解锁 nova 真跑链路。

## ① 改动点（gw/gateway.py，最小改动）

1. **补注册 `simh-nova`**：EMULATORS 字典新增 key `simh-nova`（module `gw.emulators.simh_nova`、binary_env `SIMH_NOVA_BIN`、binary_hint `third_party/simh/nova`），EMULATORS 5→6 条。
2. **altair key 归一**：`cmd_start_device` 里 emulator 经 `slot_loader.canonical()` 归一后再查 EMULATORS，使 content 侧 `simh-altair8800` 正确归一到规范 id `simh-altair-8800`。

## ② 自检结果

```
simh-nova in EMULATORS → True
simh-altair-8800 in EMULATORS → True
EMULATORS 总数: 6
canonical(simh-altair8800) → simh-altair-8800
canonical(simh-nova) → simh-nova
```

## ③ 决策链解锁

```
launch_device --device data-general-nova --dry-run
emulator=simh-nova  demo_mode=False  category=minicomputer
决策: 二进制未就位 → EMULATOR_BINARY_MISSING + doctor 指引:
     把二进制放入 third_party\simh\nova 或设环境变量 SIMH_NOVA_BIN
```

## ④ 命名注记

- content 侧 runtime 声明 `simh-altair8800`（无连字符）、`simh-nova`；经 canonical 归一后分别落规范 id `simh-altair-8800`、`simh-nova`（有连字符对齐 manifest/类名）。
