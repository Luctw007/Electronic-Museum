# TASK-357-O 完成报告（第四批 allocate 规范前置卡）

> 任务：TASK-357-O（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/第四批allocate前置_357O.md`（新增，实测 **3289 字节**）：9 台真号目录位表（1 done + 8 planned）+ BlackBerry 850 待补录、device_id 清单、allocate 结论、反链义务、许可口径、850 收官三步、验收证据。

## 二、验收证据（实测）

```
第四批allocate前置_357O.md = 3289 字节
目录实测：C-PC-000059 amstrad-cpc464 status=done、device_id=amstrad-cpc464
  其余 8 台 planned、device_id=null
  M-MP-000172 未在目录/registry 命中（仍未补录）
catalog_ref_check → 内容包 94 个/目录 1583 行；REF-01~04 全 0；FAIL 0
id_registry --report → 台账 1583 条；9 个第四批 id 在册
```

## 三、遗留/未做

1. BlackBerry 850（M-MP-000172）仍未 01 线登记、03 线补录——第四批 10/10 唯一缺口；
2. 未 allocate、未产包、未改 registry/jsonl；
3. 其余 8 台产包未启动，反链义务待产包时履行；
4. 850 固件仍「不下载、不随附、用户自备」。

## 四、漂移回写

352-O 原写「9 台真号在册 + 850 待登记」，本轮实测一致；amstrad-cpc464 已由 planned 转 done 并计入 94 包，故表内状态与包数按实回写，其余无漂移。
