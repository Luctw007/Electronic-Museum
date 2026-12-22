# TASK-352-E 完成报告

## 一、任务
承接 347-T「taxonomy 落地另卡」遗留：把 347-G 定稿方案四项候选变更落地到 taxonomy.json 工具链，并同步 media_class 推定口径。只改 02 侧 taxonomy 工具链，不改 01 线 catalog_index、不改目录 jsonl。

## 二、交付物
1. `D:\work\02\repo\docs\taxonomy.json`（改，1726→2344 字节）：①办公与计算外设新增「调制解调器」（声学耦合/直连/56K 拨号/ADSL/电缆）；②通讯与移动新增「传真机」；③手机新增世代子类（1G 模拟/2G GSM/2.5G GPRS/3G UMTS，功能机/智能手机保留）；④寻呼机名称维持「寻呼机」。
2. `tools/index/taxonomy_check.py`：无需改动（校验器与新增中分类/子类兼容，未改判定逻辑、未改输出形态）。
3. `D:\work\02\repo\docs\taxonomy_v0.7落地说明.md`（新增）：落地 diff + media_class 推定同步点 + 分片归属交接 + GSM 171 条回填另卡。

## 三、验收证据
```
① taxonomy_check.py → 共 1583 条目录落在官方树内 1583 条、孤路径 0 条（大/中/子分类均 0），落地未引入新孤路径
② catalog_ref_check → REF-01~04 全 0、FAIL 0、RC=0
③ tests/run_tests.py → PASS 21，FAIL 0
④ taxonomy.json 落地 diff 摘要（四项新增，字节 1726→2344）
```

## 四、遗留/未做
- **GSM 171 条回填另卡**：手机世代枚举已落地 taxonomy.json，171 条条目 taxonomy_path 回填另卡分步执行。
- **分片归属 01 线重建交接**：新建「调制解调器」分片 + 寻呼机分片名改「寻呼机」随 01 线 catalog_index 重建落地。
- 未改目录 jsonl、未改 01 线 catalog_index；未做任何 git 操作。
