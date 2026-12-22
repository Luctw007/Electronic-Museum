# 第四批 allocate 规范前置卡 v2（347Q）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-347-Q（02 线）。定位：接 342-K 滚动，在 BlackBerry 850 经 343-B 裁决为案 A 后更新第四批 allocate 规范前置清单。**预研不 allocate、不改 jsonl、不产包、不代 01/03 线登记。**

---

## 一、目录位表滚动（9 台真号在册 + 850 定案入册）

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
| — | **BlackBerry 850** | **M-MP-000172（已 343-B 裁决案 A，待 01 线登记 + 03 线补录目录条目）** | blackberry-850（预占） | planned（定案入册） |

## 二、device_id 清单

9 台 kebab-case（amstrad-cpc-464/atari-800/nokia-5110/motorola-startac/manchester-mark-1/ibm-701/osborne-1/ti-99-4a/palm-iii）+ `blackberry-850`（预占，待补录后启用）。

## 三、allocate 结论

**第四批无需 allocate**——9 台真号在册、BlackBerry 850 已 343-B 裁决案 A 定案入册（M-MP-000172），点头后产包直接回填 `device_id` + `status=done`。

## 四、反链义务

产包过闸后按 REF-02 回填目录反链（`规范增补_v0.6.2.md` §六）：目录条目 `device_id` 回填 + `status` planned→done，由产包线（03/05）执行；catalog_ref_check REF-02 拦截缺失。

## 五、许可口径

- 第四批 9 台 emulator **全 none**，THIRD_PARTY 三件套 + BIOS/ROM 红线（只清单级引用、不进仓不下载）。
- **BlackBerry 850 固件受版权保护**：不下载、不随附、用户自备（343-B 裁决需核实清单第 5 条）。

## 六、BlackBerry 850 补录后第四批 10/10 收官路径（三步）

1. 统筹/用户点头 → 01 线登记 M-MP-000172（name=RIM BlackBerry 850、era=1999、taxonomy=通讯与移动/手机/功能机、status=planned、device_id=null）；
2. 03 线补录目录条目并回填 `device_id=blackberry-850`、`research_doc=docs/research/hall-phone/13_BlackBerry850.md`；
3. 05 线产包（validate FAIL 0）后回填 status=done，第四批 10/10 收官、REF 四查全 0。

## 七、验收证据

```
① id_registry.py --report → 台账 1583 条；9 个第四批目录 id 均在 registry；M-MP-000172 仍未入 registry（待 01 线登记 + 03 线补录，据实登记）
② catalog_ref_check → REF-01~04 全 0、FAIL 0、RC=0
```

## 八、红线自查

不 allocate、不改 registry、不改 jsonl、不代 01/03 线登记补录；850 裁决结论照录、未擅自改案；只改 02 目录。
