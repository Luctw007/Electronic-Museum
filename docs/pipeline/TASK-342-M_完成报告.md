# TASK-342-M 完成报告

## 一、任务
核对 01 线 make_contrib_kit.py 打包的 02 侧素材清单（tools/validate 顶层 py + schema）与实盘一致，产出核对表。只核对不打包、不改 01 线脚本。

## 二、交付物
`D:\work\02\repo\docs\自测包素材核对_342M.md`（新增），核对表逐行 10 项（8 顶层校验脚本 + device_spec.schema.json + 贡献者自测包说明_v1.2.md），每行含实盘存在性/实盘字节数/清单字节数/一致性结论。

## 三、验收证据
```
① 核对表：9 项一致；validate.py 漂移（50886→53422，342-F 已改 +2536 字节），据实登记。
② build_content_manifest.py 重跑 → 条目 10 / 总字节 177096→179632 / 违规 0；validate.py 更新为 53422 B。
③ tests/run_tests.py → PASS 21，FAIL 0（素材本身健康佐证）。
④ 抽验 md5：validate.py=b634a5cc85ac488b39a9ee0ead5eacda、schema=975da7e8d4e9b9c019a46b53d60fa222（与清单一致）。
```

## 四、遗留/未做
- validate.py 漂移因 342-F 改码所致，**清单重生成时机待统筹**（本卡未代改 01 线打包脚本 make_contrib_kit.py）。
- 未改 make_contrib_kit.py、未实际打包 zip、未把 01 线文件复制进 02 仓库。
- 未做任何 git 操作。
