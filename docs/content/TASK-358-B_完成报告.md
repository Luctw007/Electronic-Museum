# TASK-358-B 完成报告（358-B · 03 内容线）

## 一、交付物清单

1. `content/atari-800/` 五件套（新增）：meta.json、runtime.json、THIRD_PARTY.md、annotations/annotations.json、assemblies/（5 个占位盒 glTF + MESHES.md）、encyclopedia.md（2561 汉字 ≥2500）。
2. 目录回填 1 条：`计算机大类_目录_v2.jsonl` 中 C-PC-000027（Atari 800）`status=done`、`device_id=atari-800`、`research_doc=hall-personal-batch2/19_Atari800.md`。
3. 本报告。

## 二、验收证据

```text
python D:/work/02/repo/tools/validate/validate.py D:/work/03/repo/content/atari-800
总计 78 条：PASS 78，FAIL 0；RC=0
```

回填节选（计算机大类_目录_v2.jsonl 第 172 行）：

```text
{"id": "C-PC-000027", "name": "Atari 800", ..., "status": "done",
 "device_id": "atari-800", ..., "research_doc": "hall-personal-batch2/19_Atari800.md"}
```

关联复核：`catalog_ref_check.py`（03 线活跃目录直扫）→ 内容包 95 个、目录条目 1583 行，REF-01 悬空 0 / REF-02 反链缺失 0 / REF-03 台账漂移 0 / REF-04 非法形态 0，**FAIL 0**。

## 三、口径执行情况

- 完全按 `29_Atari800产包口径卡.md`（293-A）执行：id=atari-800、era=1979、category=personal-computer、manufacturer=Atari；emulator=`none`（候选 Atari800/Altirra 记 THIRD_PARTY 标需核实）；media_hint=cartridge；sinks=external_crt+speaker；input_map 键盘+手柄（joy axis_x/axis_y/btn0，Atari 800 四手柄口口径）；assemblies 6 装配（whole + case/keyboard/cartridge_slot/motherboard/ports 5 glTF）；annotations 29 条（role 16 + flow 13，flow ≥10）；encyclopedia 2561 汉字保留 [S139]–[S140]；THIRD_PARTY 三件套 + ROM/卡带镜像红线。
- 红线遵守：未下载任何 ROM/卡带镜像/二进制；「需核实」只进 encyclopedia/MESHES/THIRD_PARTY，未进 role/flow（R-060 合规）。

## 四、与任务书的漂移

- 任务书 §三只写「content/atari-800/（五件套）」，未点名装配件数；本包按口径卡落地为 6 装配（whole+5 网格件，较研究卡部件分解的 7 件口径，whole 无独立 glTF、与样板 amstrad-cpc464 一致），已在口径执行情况说明，非实质漂移。
- 任务书要求「validate FAIL 0」：达标（78/78 PASS）。附注：catalog_check 全量跑仍有 CC-08 FAIL 2（apple-ii、apple-iie 为 05 线包不在 03 content 目录），为存量跨线项，与本卡无关，未新增任何 FAIL。

## 五、遗留/未做

1. 第四批剩余 7 台（Nokia 5110、StarTAC、Manchester Mark 1、IBM 701、Osborne 1、TI-99/4A、Palm III）+ BlackBerry 850 产包未做——待统筹排班/点头，本卡只产 Atari 800 1 台（任务书限定）。
2. Atari 800 的 5 个 glTF 仍为原创占位盒，真实网格建模待产图线/建模线按 MESHES.md 依据替换。
3. emulator 维持 `none`；候选 Atari800/Altirra 许可与成熟度核实未做（标「需核实」），接入合规流程待核实后另行安排。
4. 门禁收口（verify_all/sync/镜像）由统筹负责，本卡未做任何 git/镜像操作。
