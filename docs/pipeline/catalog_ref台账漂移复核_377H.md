# catalog_ref 台账漂移复核 377H

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-377-H（02 线）。定位：复核 catalog_ref_check 四条断言（REF-01~04）与 registry / 目录一致性。**只读运行，不改 registry 与 jsonl。**

## 一、实测结果

```
== 目录↔内容包引用一致性（catalog_ref_check）==
  内容包 98 个，目录条目 1583 行
  REF-01 悬空包引用：0 条
  REF-02 反链缺失：0 个
  REF-03 台账漂移：registry 1583 条 / 目录使用 1583 条（未使用 0 条）
  REF-04 关联包形态非法：0 条
FAIL 0
```

## 二、id_registry 交叉核对

```
A  家电影音         148 个 id
C  计算机          505 个 id
E  嵌入式与工业         0 个 id
G  游戏机          421 个 id
M  通讯与移动        306 个 id
P  办公与计算外设      203 个 id
X  其他             0 个 id
[report] 台账 1583 条 + 目录文件 0 个唯一 id
```

- 148 + 505 + 0 + 421 + 306 + 203 + 0 = **1583**，与 registry 行数、目录使用条数三者相等，零漂移。

## 三、判读

- 四条断言全 0、FAIL 0，与 372-H 一致；
- 本轮无新增包，故 REF-02 无反链缺口；E（嵌入式与工业）与 X（其他）两类仍 0 条，属目录未开类，不是缺 id；
- 「台账 1583 条 + 目录文件 0 个唯一 id」为 `--report` 未指定 `--files` 时的正常输出（只读台账，不扫目录文件），非异常。

## 四、红线自查

未改 registry.jsonl 与任何目录 jsonl；未改 id_registry.py；零联网零下载；只改 02 目录。
