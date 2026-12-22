# TASK-352-O 完成报告

## 一、任务
接 347-Q 滚动 v3：在 BlackBerry 850 经 343-B 裁决案 A 后，更新第四批 allocate 规范前置清单。预研不 allocate、不改 jsonl、不产包、不代 01/03 线登记。

## 二、交付物
`D:\work\02\repo\docs\第四批allocate前置_352O.md`（新增，滚动 v3）：
① 目录位表滚动——**Amstrad CPC 464 已由 03 线产包 done（第四批首包入闸，门禁 93→94 包、102→103）** + 其余 8 台 planned + BlackBerry 850 已裁决案 A 定案入册；
② device_id 清单（amstrad-cpc464 已 done + 8 台 + blackberry-850 预占）；
③ allocate 结论（无需 allocate）；④ 反链义务（amstrad-cpc464 已回填 done 为样板）；⑤ 许可口径（全 none + 850 固件不下载不随附）；⑥ 850 补录后 10/10 收官三步路径。

## 三、验收证据（三段）
```
① id_registry.py --report → 台账 1583 条；9 个第四批目录 id 在 registry；amstrad-cpc464 已 done；M-MP-000172 未入 registry（待补录）
② catalog_ref_check → REF-01~04 全 0、FAIL 0
③ tests/run_tests.py → PASS 21，FAIL 0
```

## 四、遗留/未做
- 未 allocate、未改 registry、未改 jsonl、未代 01/03 线登记补录；850 裁决结论照录、未擅自改案。
- 第四批首包 amstrad-cpc464 已产包（03 线），其余 8 台 + 850 待产包。
- 未做任何 git 操作。
