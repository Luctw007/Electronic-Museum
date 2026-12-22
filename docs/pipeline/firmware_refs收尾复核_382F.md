# firmware_refs 字段收尾复核 382F

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-382-F（02 线）。定位：复核 `firmware_refs` 字段收尾状态（347-H 采纳落地 + 352-F 收尾），确认 **99 包**零使用与 R-092 断言保持。**只读复核，不改包、不改 schema。**

## 一、字段状态

| 项 | 实测（本轮） | 结论 |
|---|---|---|
| 字段定义 | `content/schema/device_spec.schema.json`（15701 字节）保留 `firmware_refs` 定义 | 定义在册、可选 |
| 99 包使用 | 逐包扫描 `meta.json`：含 `firmware_refs` 字符串的包 **0 / 99** | 零使用 |
| 新增包 osborne-1 | meta / runtime 均无 `firmware_refs`；`bios_required=false`、`bios_guide_url=null` | 新包未引入新用法 |
| 断言 R-092 | regress 101 包 PASS 101 / FAIL 0；catalog_ref FAIL 0 | 无回归 |
| 台账状态 | 规范台账（v9 §三）维持「firmware_refs 字段：已采纳已落地」 | 维持不变 |

## 二、复核方法

1. 对 `03/repo/content`（39 包）与 `05/repo/content`（60 包）共 **99 包**的 `meta.json` 逐个读入并以字符串检索 `firmware_refs`，命中 **0**；
2. 读 schema 确认字段定义存在且非必填，故"零使用"不等于"定义缺失"——两者必须分开登记，这是本卡与"字段缺失"误判的边界；
3. 交叉核对：regress_all 101 包（含 manchester-baby / test-device 两个脚手架包）全 PASS，catalog_ref 99 包 FAIL 0，说明零使用不触发任何门禁断言；
4. 新增包 osborne-1 采用 `emulator=none` + `media_hint=floppy` + 不随附系统盘的口径，恰好是 firmware_refs 的典型"不使用场景"，登记为正向样例。

## 三、结论

字段"已采纳已落地、零使用、零回归"三项成立，且包数从 98 扩到 99 后仍保持零使用（增量包未引入新用法）；v9 台账状态无需变更。补登待办中「精确关联任务号」一项仍待补（历史遗留，不影响结论）。

## 四、红线自查

未改任何内容包、未改 schema、未改 01 线断言；零联网零下载；只读运行；只改 02 目录。
