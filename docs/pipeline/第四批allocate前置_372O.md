# 第四批 allocate 规范前置卡 v6（372O）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-372-O（02 线）。定位：滚动 367-O，登记第四批产包 allocate 规范前置。**预研不 allocate、不改 jsonl、不产包、不代 01/03 线登记。**

---

## 一、目录位表滚动（9 台真号在册 + 850 待补录）

| # | 设备 | 目录 id | device_id | status（实测） |
|---|---|---|---|---|
| 1 | Amstrad CPC 464 | C-PC-000059 | amstrad-cpc464 | **done**（第四批首包） |
| 2 | Atari 800 | C-PC-000027 | atari-800 | **done**（第四批第二包） |
| 3 | Nokia 5110 | M-MP-000016 | nokia-5110 | **done**（本轮转入，validate 84/84） |
| 4 | Motorola StarTAC | M-MP-000027 | motorola-startac | planned |
| 5 | Manchester Mark 1 | C-EC-000011 | manchester-mark-1 | planned |
| 6 | IBM 701 | C-MF-000001 | ibm-701 | planned |
| 7 | Osborne 1 | C-PC-000115 | osborne-1 | planned |
| 8 | TI-99/4A | C-PC-000063 | ti-99-4a | planned |
| 9 | Palm III | M-PD-000005 | palm-iii | planned |
| — | BlackBerry 850 | M-MP-000172（registry.jsonl 1583 条无此 id、目录无条目） | blackberry-850（预占） | 待 01 登记 + 03 补录 |

> 实测：9 台真号全部在册（**3 done + 6 planned**；nokia-5110 本轮由 planned 转入 done）；Atari 800 内容包已存在并过闸。

## 二、计划外并行产包登记（03 线，不在 9-entry allocate 清单内）

| 设备 | device_id | 来源 | 状态 |
|---|---|---|---|
| Atari 400 | atari-400 | 03 线 TASK-363-B 并行产出（362 轮执行期落盘） | **done**（validate 78/78） |
| Atari 800XL | atari-800xl | 03 线 TASK-368-B 并行产出（367 轮执行中期落盘） | **done**（validate 78/78） |
| Data General Nova | data-general-nova | 03 线 TASK-183-A 生产、368-F 网格转产（本轮入闸） | **done**（validate 84/84，C-MC-000027） |

> 说明：atari-400 / atari-800xl 属 Atari 8 位家族，data-general-nova 属小型机，均**不在 362-O 9-entry allocate 清单**内；
> 三者由 03 线在 362/367/372 轮并行产出/入闸，反链均由 03 线同步填全，catalog_ref 终检 FAIL 0。本卡只登记、不 allocate、不代 03 线改清单。

## 三、device_id 清单

9 台 kebab-case（amstrad-cpc464 / atari-800 / nokia-5110 / motorola-startac / manchester-mark-1 / ibm-701 /
osborne-1 / ti-99-4a / palm-iii）+ `blackberry-850`（预占，待补录后启用）；
计划外并行包 device_id：atari-400 / atari-800xl / data-general-nova（已 done）。

## 四、allocate 结论

**第四批无需 allocate**——9 台真号在册（3 done + 6 planned）；atari-400 / atari-800xl / data-general-nova 已由 03 线落 done；
BlackBerry 850 已裁决案 A 定案入册，补录后产包直接回填 `device_id` + `status=done`。
全量内容包终检 **98 包**（03 线 38 + 05 线 60），catalog_ref FAIL 0。

## 五、反链义务

产包过闸后按 REF-02 回填目录反链（`规范增补_v0.6.2.md` §六）：amstrad-cpc464 / atari-800 / nokia-5110 /
atari-400 / atari-800xl / data-general-nova 已回填 done 为样板；其余 6 台 + 850 产包时照做。

## 六、许可口径

- 第四批 9 台 emulator **全 none**，THIRD_PARTY 三件套 + BIOS/ROM 红线（只清单级引用、不进仓不下载）；
- Atari 800 / 400 / 800xl：Atari800/Altirra 为候选清单级引用、许可需核实（372-D 已登记）；
- data-general-nova：Open SIMH Nova 候选后端、许可需核实（372-D 已登记）；
- **BlackBerry 850 固件受版权保护**：不下载、不随附、用户自备（343-B 裁决需核实清单第 5 条）。

## 七、850 补录后第四批 10/10 收官路径（三步）

1. 统筹/用户点头 → 01 线登记 M-MP-000172（name=RIM BlackBerry 850、era=1999、taxonomy=通讯与移动/手机/功能机、
   status=planned、device_id=null）；
2. 03 线补录目录条目并回填 `device_id=blackberry-850`、`research_doc=docs/research/hall-phone/13_BlackBerry850.md`；
3. 05 线产包后回填 status=done，第四批 10/10 收官、REF 四查全 0。

## 八、验收证据

```
① registry.jsonl 1583 条；9 个第四批目录 id 均在册（3 done + 6 planned）；M-MP-000172 不在册（实测 0 命中）
② catalog_ref_check → 内容包 98 个/目录 1583 行；REF-01~04 全 0、FAIL 0
③ verify_all --daily --cache → 107/107 通过、RC=0
```

## 九、红线自查

不 allocate、不改 registry、不改 jsonl、不代 01/03 线登记补录；850 裁决结论照录、未擅自改案；只改 02 目录。
