# TASK-362-O 完成报告（第四批 allocate 规范前置卡）

> 任务：TASK-362-O（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/第四批allocate前置_362O.md`（新增，实测 **3386 字节**）：9 台真号目录位表（2 done + 7 planned）+ 850 待补录、device_id 清单、allocate 结论、反链义务、许可口径、850 收官三步、验收证据。

## 二、验收证据（实测）

```
第四批allocate前置_362O.md = 3386 字节
目录实测：C-PC-000059 amstrad-cpc464 done；C-PC-000027 atari-800 done（94→95 包）
  其余 7 台 planned、device_id=null；M-MP-000172 在 registry.jsonl 1583 条中无命中
catalog_ref_check → 内容包 95 个/目录 1583 行；REF-01~04 全 0；FAIL 0
verify_all --daily --cache → 104/104 通过、RC=0
```

## 三、遗留/未做

1. BlackBerry 850（M-MP-000172）仍未 01 线登记、03 线补录——第四批 10/10 唯一缺口；
2. 未 allocate、未产包、未改 registry/jsonl；
3. 其余 7 台产包未启动，反链义务待产包时履行；
4. 850 固件仍「不下载、不随附、用户自备」。

## 四、漂移回写

任务书写「Atari 800 已产，其余 7 台 + 850 待 allocate」，实测一致：Atari 800 已 done、内容包在 03 线、反链已回填；据此将包数 94→95、门禁 103→104 回写，无其它漂移。
