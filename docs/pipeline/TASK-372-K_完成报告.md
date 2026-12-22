# TASK-372-K 完成报告

**任务**：372-K 贡献者自测包 02 侧维护卡（02 线），核对自测包 02 侧素材与实盘一致。
**交付物**：`docs/自测包素材核对_372K.md`，实测 **2165 字节**（另 `docs/自测包内容清单_v1.2.md` 重生成 = 1568 字节）。

**执行摘要**：重跑 `build_content_manifest.py` → 条目 **10** / 总字节 **180786** / 违规 **0**；`docs/自测包内容清单_v1.2.md` 按实盘重写，10 项 md5 与 362/367 **逐字一致**（validate.py 53443 / audio_check 17482 / budget_check 11350 / catalog_check 20232 / catalog_ref_check 10005 / model_check 14486 / scaffold_device 11054 / slot_check 19474 / device_spec.schema.json 15701 / 贡献者自测包说明 7559），零漂移。本轮 372-D/E/F/G/H/J 只读复核、未改 8 校验脚本与 schema，素材可用于 01 线打包分发。全量 98 包 spec_version=0.2，不触发素材变更。

**遗留/未做**：不改 make_contrib_kit.py、不实际打包 zip、未把 01 线文件复制进 02 仓库；CONTRIBUTING v8 滚动不在清单收录范围。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；素材字节与 md5 与 362/367 完全一致，无漂移。
