# simh_altair8800 注册 356B（docs/simh_altair8800注册_356B.md · TASK-356-B）

> TASK-356-B 交付。落地 353-P 新遗留：`gw/emulators/simh_altair_8800.py` 模块已存在但未注册进网关 EMULATORS 字典，补注册并自检。

## ① 改动点（gateway.py EMULATORS，最小改动）

- 新增条目 key `simh-altair-8800`（规范槽位 id，与 manifest slot_id、模块类名一致）：
  - `module`: `gw.emulators.simh_altair_8800`
  - `binary_env`: `SIMH_ALTAIR_BIN`
  - `binary_hint`: `third_party/simh/altair8800`
- 命名注记：03 线 altair-8800 runtime 声明 `simh-altair8800`（无连字符），slot_loader.ALIASES 归一为 `simh-altair-8800`（有连字符），注册用规范 id（TASK-206-A 已知命名差异，[需核实] 建议 03 线后续统一）。

## ② 自检命令结果

```
simh-altair-8800 in EMULATORS → True
注册 module: gw.emulators.simh_altair_8800
注册 binary_hint: third_party\simh\altair8800
EMULATORS 总数: 5（原 4）
slot_loader.slots_available()['simh-altair-8800'].module → gw.emulators.simh_altair_8800（binary_path=None → dry-run）
```

## ③ 真跑链路解锁佐证

```
python -m gw.emulators.simh_altair_8800 --check-binary → "SIMH Altair 8800 二进制缺失（third_party/simh/altair8800 或 SIMH_ALTAIR_BIN）"
python scripts/launch_device.py --device altair-8800 --dry-run →
  emulator=simh-altair8800 → simh-altair-8800
  决策: 二进制未就位 → EMULATOR_BINARY_MISSING + doctor 指引（把二进制放入 third_party\simh\altair8800 或设 SIMH_ALTAIR_BIN）
python gw/gateway.py --healthcheck → 网关 0.2.0（协议 v2）| 槽位 8 个 | 完工包 94 / wip 0  rc=0
```

## ④ 声明

- 只改 gateway.py（补 EMULATORS 一条）+ 本说明文档；不下载/编译二进制，二进制仍由用户自备。
