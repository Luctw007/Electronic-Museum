# catalog_index 重建 351B（docs/catalog_index重建_351B.md · TASK-351-B）

> TASK-351-B 交付。承接 02 线 347-J 移交，重建 01 线 catalog_index 分片对齐目录权威 1583 条。本轮唯一动 catalog_index 分片的卡。

## ① 重建输入

- registry 1583 条（`02/repo/docs/catalog/registry.jsonl`）+ 03/05 线目录五文件（计算机大类 v2 / 通讯与移动大类 v3 / 家电影音与外设大类 v2 / 游戏机与手持大类 v2 / 电子宠物类增补 v1）+ 复验工具 `catalog_ingest.py --from-work --shard`（写分片）。

## ② 片数 / 总数变化

| 项 | 重建前（stale） | 重建后 |
|---|---|---|
| 片数 | 27 片 | **24 片**（按 taxonomy 中分类重算） |
| 总条数 | 888 条 | **1583 条** |
| 格式错 | 463（v1 无前缀 id） | **0** |
| 重复 | 0 | **0** |
| max 片 | 126 | **250**（游戏机__街机，≪ SHARD_MAX 5000） |

- 每片含当前目录权威 id（有前缀 slug id），对齐 02 线 schema 口径，无 v1 时代无前缀 id。

## ③ 复验命令结果转录

```
catalog_ingest --from-work --stats：文件 5；行 1583；唯一 id 1583；大分类 5；中分类 24；子分类 64；错误 0  RC=0
catalog_ingest --from-work --gate --gate-verify：摄取 5 文件 1583 行，错误 0；verify：24 片 / 1583 行，通过  RC=0
catalog_ref_ci：内容包 93 个，目录条目 1583 行；REF-01 悬空 0 / REF-02 反链缺失 0 / REF-03 台账漂移 0（registry 1583 = 目录 1583）/ REF-04 形态非法 0；FAIL 0  RC=0
gen_catalog_bundle --verify：24 片 / 1583 行，通过  RC=0
```

## ④ 清理登记

- 重建后清理 10 个 v1 时代孤儿分片（旧 taxonomy 已被重归类取代、不在新 manifest 中）：扫描仪/磁盘驱动器/调制解调器/输入设备/影音播放机/随身听/传呼机/卫星电话/无绳电话/车载电话——磁盘 jsonl 24 = manifest 声明 24，无孤儿。
