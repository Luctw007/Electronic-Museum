# schema 0.3 落地复核 377J

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-377-J（02 线）。定位：复核 schema 0.3 落地状态与 98 包 spec_version 兼容性。**只读扫描，不改 schema 与包。**

## 一、schema 实盘

| 项 | 实测 |
|---|---|
| 文件 | `02/repo/content/schema/device_spec.schema.json` |
| 字节数 | 15701 |
| 对应规范 | 内容包规范 v0.6.4 + schema 0.3（规范台账 v7 登记） |

## 二、98 包 spec_version 分布

| spec_version | 包数 |
|---|---|
| 0.2 | 98 |
| 0.3 | 0 |
| 缺失 | 0 |
| 其他 | 0 |

- 逐包读取 `meta.spec_version`（注意字段位于 `meta` 对象内，不在顶层——这是扫描时最常见的踩坑点，本卡按 `meta` 路径读取）。

## 三、兼容性判读

- schema 0.3 为**向后兼容**版本：0.2 包无需迁移即通过校验（regress 100 包 PASS 100、verify_all pkg 步 FAIL 0 佐证）；
- 0.3 新增字段均为可选，无包使用 → 无迁移压力，也意味着 0.3 特性尚无真实用例（登记为"待首个 0.3 包验证"）；
- 与 372-J 结论一致，零回归。

## 四、遗留

- 尚无 spec_version=0.3 的包，schema 0.3 新字段仍缺真实用例覆盖；建议后续产包时择一台试产 0.3 包（排期归统筹，本卡不做）。

## 五、红线自查

未改 schema、未改任何包 meta；零联网零下载；只改 02 目录。
