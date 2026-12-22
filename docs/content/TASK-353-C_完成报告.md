# TASK-353-C 完成报告

## 一、交付物清单

- `D:\work\03\repo\content\amstrad-cpc464\`（Amstrad CPC 464 完整内容包，五件套齐备）：
  - `meta.json`（meta + assemblies + components + runtime，4 装配体：whole/keyboard_chassis/monitor/power_supply，10 组件，25 条标注）
  - `runtime.json`（runtime 块独立副本，与 meta.json 中 runtime 块一致）
  - `annotations\annotations.json`（25 条标注，无孤儿）
  - `encyclopedia.md`（2,505 汉字，≥2,500 达标）
  - `THIRD_PARTY.md`（三件套 + 固件/ROM/镜像红线段）
  - `assemblies\keyboard_chassis.gltf`、`monitor.gltf`、`power_supply.gltf`（原创占位盒，node 名=装配体 id）
  - `assemblies\MESHES.md`
- 目录回填：`计算机大类_目录_v2.jsonl` 中 C-PC-000059 的 status 置 done、device_id 补 amstrad-cpc464（只改这两字段，id/name/era 不动）。
- 产包以 pdp8 为样板模板，适配 Amstrad CPC 464 的 Z80+64KB+内置磁带机+专用显示器架构；占位盒 glTF 沿用 8 顶点 12 三角面单位盒格式，node name 严格等于装配体 id。

## 二、逐条验收命令日志与退出码

1. `python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\amstrad-cpc464` → `总计 66 条：PASS 66，FAIL 0`，退出码 0。
2. `python D:\work\02\repo\tools\validate\model_check.py D:\work\03\repo\content\amstrad-cpc464` → MR-01~04 全部 PASS（每件 12 三角面 ≤20,000），退出码 0。
3. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → `结果：103/103 通过`，退出码 0，`VERIFY_RC=0`。
4. 回填后 `python D:\work\02\repo\tools\validate\catalog_ref_check.py` → `FAIL 0`（REF-01~04 均 0），退出码 0，`CATREF_RC=0`。
5. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → `摄取 5 文件 1583 行，错误 0`，退出码 0，`INGEST_RC=0`。
6. 自证：encyclopedia.md 汉字 2,505（正则统计，≥2,500）；annotations 25 条定义数与引用数一致，孤儿 0。

## 三、与任务书的漂移

无实质漂移。按任务书择 Amstrad CPC 464（C-PC-000059，device_id=amstrad-cpc464）试产完整包，五件套齐备，原创占位盒网格未下载任何第三方 glTF/贴图/ROM。接口尺寸、扩展口针脚、电源参数、Z80 主频等未取得权威来源者一律在 encyclopedia.md 标「需核实」，未编造精确值。validate 过程中发现并修复了三类问题：role 标注含「需核实」未定标记（R-060）、runtime output_sinks surface 用了非法值 screen（R-084，改 external_crt）、input_map 键名 keyboard 非法（R-086，改 power/reset/enter/space/escape）、media_hint cassette 不在枚举（R-002/003，改 tape）。修复后 validate FAIL 0。回填只改 status/device_id 两字段，id/name/era 未动，validate 与 model_check 均通过后才行回填。

## 四、遗留/未做

- 其余 8 台第四批产包（Atari 800、Nokia 5110、Motorola StarTAC 等）仍为 planned，本卡不产，留待后续批次按同一样板试产。
- 353-F 将把已有包的占位盒转真实网格，本卡新产包仍为占位盒，真实网格待后续转产，MESHES.md 已记录目标外观与尺寸依据。
- ROM/系统镜像/模拟器二进制一律不随附，由使用者自备合法授权副本。
- Caprice32/Arnold 模拟器许可与成熟度仍「需核实」，runtime.emulator 暂记 caprice32、version 标需核实。
- 扩展口针脚、电源电压、显示器制式等参数待权威来源补齐后更新 meta.json 与 encyclopedia.md。本卡不做任何 git 操作，正式收口统一由统筹负责。
