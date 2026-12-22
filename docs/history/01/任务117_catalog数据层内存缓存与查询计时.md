# 任务 117（01 线）：catalog 数据层内存缓存与查询计时

> 编号：TASK-117 · 所属：01 工程线（引擎/网关/门禁/工具链）· 执行账号：新账号 A

## 适用

01 执行账号（"新账号 A"）。为图鉴目录数据层补齐内存缓存命中统计与查询耗时计量，量化 1484 条目录的读取性能。

## 前置

- `01/godot/scripts/catalog_data.gd`：已有 `_shard_cache`（分片零 IO 缓存）、`load_shard/build_index/search/get_summary`（TASK-56A）。
- `01/scripts/catalog_panel_check.py`：目录面板/数据层自检入口。
- `01/scripts/catalog_ingest.py`：`--from-work --stats` 行数/分片口径。
- `01/godot/content/catalog/meta.json` + `data/*.json`：1484 条 / 28 中分类。

## 交付物

- [ ] `01/godot/scripts/catalog_data.gd`：新增缓存命中/未命中计数与查询计时（用 `Time.get_ticks_usec()` 计量 `load_shard/search`），在 `get_summary()` 暴露 `cache_hits/cache_misses/query_us`（命名避开 `get_meta/get_index` 等原生冲突）。
- [ ] `01/scripts/catalog_panel_check.py`：如需，输出计时与命中口径。
- [ ] `01/docs/TASK-117_完成报告.md`。

## 验收

1. 粘贴 `python 01/scripts/catalog_panel_check.py` 输出（含缓存命中次数、查询耗时 ms）。
2. 粘贴 `python 01/scripts/catalog_ingest.py --from-work --stats` 输出（1484 条 / 28 中分类）。

## 约束 / 红线

- 只修改 `01/godot/` 与 `01/scripts/`；不动 `01/godot/content/catalog/` 数据分片。
- 不做 git 操作、代理或推送；永不下载 ROM/二进制。
- 遵循 Godot 4.4 命名纪律（新增字段/方法名不与 Object/Node 原生方法冲突，如 `get_meta/get_index`）；`:=` 显式标注类型。

## 预算

150–300 积分，建议 230。

## 完成报告

写至 `01/docs/TASK-117_完成报告.md`，正文 500–600 字（不含粘贴日志证据块）。