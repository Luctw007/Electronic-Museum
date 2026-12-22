# TASK-347-J 完成报告

## 一、任务
承接 342 轮遗留第 7 条与 342-O「27 片 vs 24 片」差异，产出 02 侧口径统一说明与重建交接单。只读核查 + 出交接单，不改 01 线 catalog_index。

## 二、交付物
`D:\work\02\repo\docs\catalog_index_stale处理_347J.md`（新增）：
① 口径统一（24 片/1583 行历史预设 vs 27 片/888 行实盘 vs 1583 当前权威，逐条边界）；
② stale 实况（888 落后 registry 1583、格式错 463 为 stale 快照 slug id、均衡健康 max 126≪5000）；
③ 重建交接单（重建输入/期望产出/本线只登记不改）；
④ 与 347-I/347-O 交叉依赖登记。

## 三、验收证据
```
① 片数 27/27、各片行数 manifest count=实盘、总和 888、重复 0、格式错 463（一次性只读脚本核对，未落盘）
② catalog_ref_check → REF-01~04 全 0、FAIL 0、RC=0
③ 只读操作，未改 01 线 catalog_index 任何文件
```

## 四、遗留/未做
- **重建移交 01 线**：catalog_index stale 重建属 01 线职责，本卡只出交接单、未代改。
- 未重跑/修改 collect_index.py、未改 01 线 catalog_index、未改 registry。
- 未做任何 git 操作。
