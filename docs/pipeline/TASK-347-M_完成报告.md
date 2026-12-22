# TASK-347-M 完成报告

## 一、任务
接 342-M 滚动：核对 02 侧素材清单与实盘一致（含 342-F/347-H 改码后的字节漂移），并更新 02 侧清单。只核对不打包、不改 01 线脚本。

## 二、交付物
`D:\work\02\repo\docs\自测包素材核对_347M.md`（新增），核对表 10 项：
- validate.py 漂移（53422→53443，347-H 改 R-071）；schema 漂移（14568→15701，347-H 加 firmware_refs）；其余 8 项一致。
- build_content_manifest.py 重跑更新清单（总字节 179632→180786，违规 0）。
- md5 抽验：validate.py=0434768875b2e0dee3285d8d53bf482c、schema=4ca776c86264f35646ff391dd92c732c。

## 三、验收证据
```
① 核对表（实盘 vs 清单逐行比对，validate.py/schema 漂移据实登记）
② build_content_manifest.py → 条目 10 / 总字节 179632→180786 / 违规 0
③ tests/run_tests.py → PASS 21，FAIL 0
```

## 四、遗留/未做
- 清单重生成时机移交：本卡未代改 01 线打包脚本 make_contrib_kit.py。
- 未改 make_contrib_kit.py、未实际打包 zip、未把 01 线文件复制进 02 仓库。
- 未做任何 git 操作。
