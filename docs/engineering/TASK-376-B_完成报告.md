# TASK-376-B 完成报告

> 对应任务书：`01/任务376-B_simh-hp2100 注册与 altair key 命名统一卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/gw/gateway.py`（改：EMULATORS 增 `simh-hp2100`、新增模块级 `CANONICAL_ALIASES`）
- [x] `01/repo/01/scripts/slot_loader.py`（改：canonical 升级为两阶归一，新增 `_norm_key` / `_canonical_table`，补 `import re`）
- [x] `01/repo/01/docs/simh_hp2100注册_376B.md`（新增，2474 字节）
- [x] 本报告

## 二、执行过程

1. 复现缺口：不跑 `apply_slots` 直接探 `gateway.EMULATORS`，改前只有 6 条、无 simh-hp2100；跑 apply_slots 后才由 manifest 补入，裸网关探针因此误判 `EMULATOR_NOT_FOUND`。
2. 补内置注册：按 simh-nova 条目同构写 `simh-hp2100`（module / binary_env / binary_hint / device_class=minicomputer），保持字段顺序与既有条目一致。
3. 统一 altair 命名：新增 `CANONICAL_ALIASES` 作显式别名单一真相源；把 `slot_loader.canonical` 从「穷举 ALIASES 单查」改为「显式别名 + 去分隔符匹配注册表 canonical id」两阶，兼容 03 线现用写法与下划线、裸名等变体。
4. 回归：m0_check 全通过（未注册模拟器仍返回 EMULATOR_NOT_FOUND，说明收紧未误伤）；slot_consistency 完工包 98、SC-01 违规 0。

## 三、验收结论

hp2100 从「仅靠槽位自动注册」升级为「内置注册 + 槽位注册」双保险，裸网关探针不再漏判；altair 的三种写法（`simh-altair8800` / `simh-altair-8800` / `simh_altair_8800`）与裸名 `altair-8800` 统一落到 canonical id，别名兜底由穷举改为归一匹配，后续新增 SIMH 机型不必逐条加别名。旧别名 `mame→mame-apple2`、`simh→simh-pdp8` 行为不变，无回归。

## 四、自证

探针输出：EMULATORS 7 条；`simh-hp2100 in EMULATORS: True`、`altair canonical in EMULATORS: True`；六种写法逐个归一正确。文档 2474 字节。改动仅两文件、均可单文件回滚（注册表整段摘除 / canonical 退回单查 ALIASES）。

## 五、遗留 / 未做

① 03 线 `content/altair-8800/runtime.json` 仍写 `simh-altair8800`，01 侧已兼容，建议 03 线后续统一为 `simh-altair-8800`（跨线交归属线）；② hp2100 二进制未装，真跑仍 `EMULATOR_BINARY_MISSING`；③ 按军规①未跑全量门禁，仅做 m0 与槽位两项局部回归。

## 六、与任务书的漂移与红线

任务书要求「altair key canonical 归一」，实现选择两阶解析而非再加一条别名——功能等价且更彻底（新机型自动归一），属口径内扩充，特此回写。另注：实测 hp2100 本可由 apply_slots 注册，真正缺的是内置条目，故实现落在 EMULATORS。红线：只改 01；未改 02 线 registry；未下载二进制。

## 验收日志

命令：canonical / EMULATORS 探针（`cd 01/repo/01 && python -c ...`）

```
EMULATORS: ['fake', 'mame-apple2', 'simh-altair-8800', 'simh-hp2100',
            'simh-nova', 'simh-pdp8', 'stella']
simh-hp2100     -> simh-hp2100
simh-altair8800 -> simh-altair-8800
simh-altair-8800 -> simh-altair-8800
simh_altair_8800 -> simh-altair-8800
altair-8800     -> simh-altair-8800
simh-hp-2100    -> simh-hp2100
mame            -> mame-apple2
hp2100 in EMULATORS: True
altair canonical in EMULATORS: True
```

命令：`python 01/scripts/m0_check.py` / `slot_consistency_check.py`

```
M0 验收全部通过 ✔
  [PASS] 未注册模拟器返回 EMULATOR_NOT_FOUND
汇总：完工包 98，声明 slot 0，SC-01 违规 0
```
