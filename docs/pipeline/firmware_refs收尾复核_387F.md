# firmware_refs 字段收尾复核 387F

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-387-F（02 线）。定位：复核 `firmware_refs` 字段收尾状态（347-H 采纳落地 + 352-F 收尾），确认 **100 内容包**零使用与 R-092 断言保持。**只读复核，不改包、不改 schema。**

## 一、字段状态

| 项 | 实测（本轮） | 结论 |
|---|---|---|
| 字段定义 | `content/schema/device_spec.schema.json`（15701 字节，md5 4ca776c8…）保留 `firmware_refs` 定义 | 定义在册、可选 |
| 包数扫描面 | 102 份 `meta.json`（03 线 40 + 05 线 60 + 02 脚手架 2） | 全覆盖 |
| `firmware_refs` 使用 | 逐份字符串检索：命中 **0 / 102** | 零使用 |
| 新增包 motorola-startac | meta / runtime 均无 `firmware_refs`；固件红线写在 THIRD_PARTY.md 正文，不落字段 | 新包未引入新用法 |
| 断言 R-092 | regress_all 102 包 PASS 102 / FAIL 0；catalog_ref FAIL 0 | 无回归 |
| 台账状态 | 规范台账（v10 §三）维持「firmware_refs 字段：已采纳已落地」 | 维持不变 |

## 二、复核方法

1. 遍历 `03/repo/content`、`05/repo/content`、`02/repo/content` 下所有含 `meta.json` 的目录（102 个），逐份读入并以字符串检索 `firmware_refs`，命中 0；
2. 读 schema 确认字段定义存在且非必填 —— "零使用"不等于"定义缺失"，两者必须分开登记，这是本卡与"字段缺失"误判的边界；
3. 交叉核对：regress_all 102 包（含 manchester-baby / test-device 两脚手架）全 PASS，catalog_ref 100 包 FAIL 0，说明零使用不触发任何门禁断言；
4. 新增包 motorola-startac 采用 `emulator=none` + 不随附固件/基带镜像的口径，与 osborne-1 同为 firmware_refs 的典型"不使用场景"，登记为正向样例。

## 三、结论

字段"已采纳已落地、零使用、零回归"三项成立，且包数由 99 扩到 100 后仍保持零使用（增量包未引入新用法）；规范台账 v10 状态无需变更。补登待办中「精确关联任务号」一项仍待补（历史遗留，不影响结论）。

## 四、红线自查

未改任何内容包、未改 schema、未改 01 线断言；零联网零下载；只读运行；只改 02 目录。
