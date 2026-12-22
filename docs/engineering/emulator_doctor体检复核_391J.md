# emulator_doctor 体检复核 391J（docs/emulator_doctor体检复核_391J.md · 391-J · 工程线）

> 任务号：391-J｜线：01 工程线｜轮次：391 轮｜日期：2026-12-10
> 上游母本：`docs/emulator_doctor体检复核_386J.md`（2728 字节）
> 许可：本文档随《箱庭电子博物馆》项目以 MIT 许可发布（Copyright © 2026 箱庭电子博物馆项目作者）

## ① 本轮实测·默认阈值（45s）尾部三态

```
$ time python //LUCTW/work/01/repo/01/scripts/emulator_doctor.py     # 全跑 3m18.093s
[OK] mame_binary        ...\third_party\mame\mame.exe ver=（探测失败: Command '[...mame.exe', '-version']' timed out after 45.0 seconds）
[OK] simh_binary        ...\third_party\simh\pdp8.exe ver=CPU:PC  ORDATAD(rdx=8, wd=15, off=0, dep=1, ...)
[OK] stella_binary      ...\third_party\stella\stella.exe ver=（无输出）
[OK] gateway_self_test  网关可正常起停（端口 17338）
[HINT] rom_location_hint ROM 红线：仅提示位置、不自动下载（apple2/simh/a2600）
[OK] slot:fake / slot:fake-slot（native 后端，无二进制要求）
[OK] slot:mame-apple2   ...mame.exe ver=（探测失败: timed out after 45.0 seconds）
[MISSING] slot:simh-altair-8800 third_party\simh\altair8800
[MISSING] slot:simh-hp2100   third_party/simh/hp2100
[MISSING] slot:simh-nova     third_party\simh\nova
[OK] slot:simh-pdp8 / slot:stella
[HINT] slot_media_dirs    介质目录 0 个
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
rc=0
```

## ② 本轮实测·180s 阈值（验证 mame 是否为阈值问题）

```
$ DCM_MAME_PROBE_TIMEOUT=180 time python scripts/emulator_doctor.py       # 全跑 4m13.906s
[OK] mame_binary        ...\third_party\mame\mame.exe ver=0.289 (mame0289)
[OK] slot:mame-apple2   ...\third_party\mame\mame.exe ver=0.289 (mame0289)
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
rc=0
```

- 两次运行**三态计数完全相同**（OK 9 / MISSING 3 / HINT 2），唯一差别是 mame 两条的 `ver` 字段：45s 下为"探测失败"，180s 下为 `0.289 (mame0289)`。
- 结论：mame 二进制本身完好，探测失败纯属**阈值 < 实际启动耗时**（详见 391-S）。

## ③ 三态统计与 rc 口径

| 状态 | 项数 | 明细 |
|---|---|---|
| OK | 9 | mame_binary、simh_binary、stella_binary、gateway_self_test、slot:fake、slot:fake-slot、slot:mame-apple2、slot:simh-pdp8、slot:stella |
| MISSING | 3 | slot:simh-altair-8800、slot:simh-hp2100、slot:simh-nova（全为待装二进制，见 391-H） |
| HINT | 2 | rom_location_hint、slot_media_dirs（介质目录 0 个） |
| FAIL | 0 | — |

- "阻断 3 项"与"rc=0"并存是既有口径：doctor 对 MISSING 只统计、不置 rc；硬门禁在 `release_check` 的 R2/R6（本轮均 PASS）。

## ④ 与 386-J 对照（本轮变化）

| 项 | 386-J | 391-J | 变化 |
|---|---|---|---|
| 体检项总数 | 14 | 14 | 持平 |
| 阻断项 | 3（待装二进制） | 3（同） | 持平 |
| mame 版本 | `0.289 (mame0289)` | 45s：探测失败 / 180s：`0.289` | **阈值回归** |
| 单次全跑耗时 | 未记 | 45s 阈值 3m18s / 180s 阈值 4m14s | 新增量化 |
| gateway_self_test | OK（17338） | OK（17338） | 持平 |
| 末尾 WMIC 提示 | 有 | 仍有（环境侧） | 持平 |
| rc | 0 | 0 | 持平 |

## ⑤ 诊断价值（本轮新增）

- doctor 单次耗时由 mame 两条探测主导：45s 阈值时约 2×45s 超时 + 2×9s 杀进程开销 + pdp8 约 29s；180s 阈值时约 2×120s。
- 该耗时结构说明：**doctor 的耗时 ≈ mame 探测耗时之和**，与网络协议无关，属共享盘 316 MB 二进制的进程加载 IO。

## 遗留与下轮复测项

1. mame 探测阈值：本环境实测 >117s，建议默认置 `DCM_MAME_PROBE_TIMEOUT=180`；默认值是否上调需单开卡（391-S）。
2. 三处二进制仍待用户安装（391-H）；WMIC 拦截提示仍在本机输出尾部（391-Q）。
3. doctor 不判 rc 的设计保持不变；下轮复核仍以"三态 + rc + 耗时"三列登记。
