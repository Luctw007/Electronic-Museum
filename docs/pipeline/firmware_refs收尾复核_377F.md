# firmware_refs 字段收尾复核 377F

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-377-F（02 线）。定位：复核 firmware_refs 字段收尾状态（347-H 采纳落地 + 352-F 收尾），确认 98 包零使用与 R-092 断言保持。**只读复核，不改包。**

## 一、字段状态

| 项 | 实测 | 结论 |
|---|---|---|
| 字段定义 | `content/schema/device_spec.schema.json`（15701 字节）保留 `firmware_refs` 定义 | 定义在册、可选 |
| 98 包使用 | 逐包扫描 meta.json：含 `firmware_refs` 字符串的包 **0 / 98** | 零使用 |
| 断言 R-092 | verify_all 断言保持（media:none 与 firmware 引用口径） | 无回归 |
| 台账状态 | 规范台账「firmware_refs 字段：已采纳已落地」（v7 §三） | 维持 |

## 二、复核方法

1. 对 `03/repo/content`（38 包）与 `05/repo/content`（60 包）共 98 包的 meta.json 逐个读入并以字符串检索 `firmware_refs`，命中 0；
2. 读 schema 确认字段定义存在且非必填，故"零使用"不等于"定义缺失"，两者需分开登记（这是本卡与"字段缺失"误判的边界）；
3. 交叉核对 catalog_ref 与 verify_all 的 pkg 步均为 FAIL 0，说明零使用不触发任何门禁断言失败。

## 三、结论

字段"已采纳已落地、零使用、零回归"三项成立；v7 台账状态无需变更，补登待办中「精确关联任务号」一项仍待补（历史遗留，不影响结论）。

## 四、红线自查

未改任何内容包、未改 schema、未改 01 线断言；零联网零下载；只改 02 目录。
