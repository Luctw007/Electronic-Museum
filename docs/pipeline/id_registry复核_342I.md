# id_registry 一致性复核卡 342I（命令面 + 统计 + verify + 结论）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-342-I（02 线）。定位：滚动 337-L 月度审计，复核 id_registry 台账与目录 1583 条一致性。**只读复核，不 allocate、不 rebuild、不改 registry。**

## 一、--help 输出摘录（命令面确认）

```
usage: id_registry.py [-h] [--report] [--files [FILES ...]] {allocate,rebuild,verify} ...
目录 ID 注册表服务（TASK-57B）
positional arguments:
  {allocate,rebuild,verify}
    allocate            顺序分配新 id
    rebuild             从目录已用合法 id 重建台账（幂等）
    verify              扫描目录文件 id，报重复/越界/格式错
options:
  --report              按大类码使用统计
  --files [FILES ...]   报告/统计时扫描的目录文件
```

命令面：allocate / rebuild / verify 三子命令 + --report / --files 两选项，与 337-L 基线一致。

## 二、--report 各大类码使用统计（实测）

```
A  家电影音         148 个 id
C  计算机          505 个 id
E  嵌入式与工业         0 个 id
G  游戏机          421 个 id
M  通讯与移动        306 个 id
P  办公与计算外设      203 个 id
X  其他             0 个 id
其它（无前缀/非法）      0 个 id
[report] 台账 1583 条 + 目录文件 0 个唯一 id
```

## 三、verify 五个目录文件结果

```
[verify] 扫描 1583 个 id：重复 0，格式错 0，越界 0（RC=0）
```

逐文件判定：计算机大类 v2 / 通讯与移动大类 v3 / 家电影音与外设大类 v2 / 游戏机与手持大类 v2 / 电子宠物类增补 v1 —— 合计 1583 条，重复 0 / 越界 0 / 格式错 0。

## 四、一致性结论

- **registry 1583 条 = 目录 1583 条、未使用 0**（与 catalog_ref REF-03 交叉一致）。
- 与 337-L 月度审计基线对比：**无漂移**（1583 = 1583，无重号，前缀最大号清单不变）。
- 340 轮 5 新包（defender-arcade G-AC-000008 / qbert-arcade G-AC-000017 / game-and-watch G-HH-000001 / game-gear G-HH-000009 / dial-up-modem P-IN-000021）均已在目录真号在册，无需 allocate。

## 五、红线自查

只读复核：未 allocate、未 rebuild、未改 registry.jsonl、未改目录 jsonl；跨线文件只读；只改 02 目录。
