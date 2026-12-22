# TASK-372-M 完成报告

**任务**：372-M 模拟器清单同步卡（02 线），复跑 registry / 模拟器清单 / 槽位实盘三方对照（含 simh-nova 注册后 34 台口径收敛核查）。
**交付物**：`docs/模拟器清单同步_372M.md`，实测 **2322 字节**。

**执行摘要**：三方对照实测：emulators_registry（02 母表 `docs/emulators_registry.json`）**34 条**、`其它信息/模拟器清单_20261106.md`（6141 字节）仍 **30 条**、01 线槽位实盘 **7 个 manifest**（fake-slot / mame-apple2 / simh-altair-8800 / simh-hp2100 / simh-nova / simh-pdp8 / stella）。「30→34 口径收敛」**仍未发生**：registry 侧无新增无回退（simh-nova 早已在册），清单侧未重生成，差异仍为 4 条（openmsx / simh-hp2100 / simh-nova / simh-altair-8800），原因是 `gen_emulator_doc.py` 未重跑（产物落其它信息，非 02 红线范围）。本轮 03 线并行 data-general-nova 的 runtime.emulator=simh-nova，复用既有条目、不新增 registry 计数。

**遗留/未做**：不改 emulators_registry.json/md、不改 01 线文件、不改其它信息侧清单；清单收敛待其它信息侧重跑生成（本线只登记建议）。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；任务书目标含「simh-nova 注册后 34 台口径收敛」，实测收敛仍未发生（registry 34 / 清单 30，与 367-M 一致），已据实登记，未代修。
