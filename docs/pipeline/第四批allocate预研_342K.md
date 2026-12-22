# 第四批 allocate 预研卡 342K（目录位 + device_id + 结论）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-342-K（02 线）。定位：为第四批 9 台真号在册设备 + BlackBerry 850 起草规范侧前置清单，并预研 allocate 结论。**预研不 allocate、不改 jsonl、不产包、不代 03 线补录。**

---

## 一、目录位表（9 台 planned 真号在册）

| # | 设备 | 目录 id | device_id | status |
|---|---|---|---|---|
| 1 | Amstrad CPC 464 | C-PC-000059 | amstrad-cpc-464 | planned |
| 2 | Atari 800 | C-PC-000027 | atari-800 | planned |
| 3 | Nokia 5110 | M-MP-000016 | nokia-5110 | planned |
| 4 | Motorola StarTAC | M-MP-000027 | motorola-startac | planned |
| 5 | Manchester Mark 1 | C-EC-000011 | manchester-mark-1 | planned |
| 6 | IBM 701 | C-MF-000001 | ibm-701 | planned |
| 7 | Osborne 1 | C-PC-000115 | osborne-1 | planned |
| 8 | TI-99/4A | C-PC-000063 | ti-99-4a | planned |
| 9 | Palm III | M-PD-000005 | palm-iii | planned |
| — | BlackBerry 850 | **M-MP-000172（目录条目缺失）** | blackberry-850（预占） | 待补录 |

## 二、device_id 清单

9 台：`amstrad-cpc-464` / `atari-800` / `nokia-5110` / `motorola-startac` / `manchester-mark-1` / `ibm-701` / `osborne-1` / `ti-99-4a` / `palm-iii`；另 `blackberry-850`（**预占**，待 03 线补录 M-MP-000172 后启用）。

## 三、allocate 结论

**第四批无需 allocate**——9 台目录 id 已真号在册（planned），点头后产包直接回填 `device_id` + `status=done`；与第三批「占位 0xx 待 allocate」不同（第四批目录 id 已由 03 线预先真号在册）。

## 四、反链义务

产包过闸后按 REF-02 回填目录反链（`规范增补_v0.6.2.md` §六「反链义务」）：目录条目 `device_id` 回填 + `status` planned→done，由产包线（03/05）执行；catalog_ref_check REF-02 拦截缺失。

## 五、许可口径

第四批 9 台 emulator **全 none**（无成熟模拟器），THIRD_PARTY 三件套（来源 URL + 获取日期 + 许可分档）+ BIOS/ROM 红线（只清单级引用、不进仓不下载、无来源标需核实）。

## 六、BlackBerry 850 补录后第四批 10/10 收官路径

1. 03 线补录 `M-MP-000172`（BlackBerry 850 目录条目，通讯与移动大类）；
2. 第四批口径卡 9/10 → 10/10；
3. 用户点头 → 产包排轮 → 直接回填 device_id + status=done；
4. 第四批 10/10 收官，REF 四查全 0。

## 七、验收证据

```
① id_registry.py --report → 台账 1583 条；A 148/C 505/G 421/M 306/P 203（9 个第四批目录 id 均在 registry，无撞号）
② catalog_ref_check → REF-01~04 全 0、FAIL 0、RC=0
```

## 八、红线自查

不 allocate、不改 registry、不改 jsonl、不代 03 线补录；目录 id 以实值为准；零联网零下载；只改 02 目录。
