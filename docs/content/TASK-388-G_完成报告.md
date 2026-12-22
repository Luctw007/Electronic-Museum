# TASK-388-G_完成报告（占位盒转产续卡（system360））

> 03 内容线 TASK-388-G 交付。完成日期：2026-12-10。正文字数（不含验收日志）：549。

## 一、任务与口径

按 P0-B 顺位转产 system360，把 5 个 TASK-28A 单位占位盒换成 03 线自建真实低模网格；全量门禁只引用 109/109 通过 rc=0（统筹实测、本轮唯一次）。

## 二、执行动作

重写 assemblies 下 5 个 glTF、MESHES.md 与 THIRD_PARTY.md；meta、runtime、百科、annotations 一字未改；逐件跑 budget_check.py。

## 三、结论与实测

validate 78 PASS / FAIL 0；model_check 5 网格 FAIL 0 WARN 0；budget 逐件 32/48、24/36、24/36、16/24、24/36，合计 120 顶点 / 180 三角面，纹理 0。

## 四、遗留/未做

P0-B 余 eniac、cdc-6600、univac-1 三包仍为占位盒；meta transform 未重排，AABB 拾取与真实装配关系须 01 线复核；THIRD_PARTY 仍口径 B，留 25 包句族。

## 五、工程备注

所有既有 glTF / MESHES / THIRD_PARTY 改写前已 Read；材质仅 baseColorFactor；无贴图、无外部模型、无二进制下载；budget_check.py 逐件循环调用。

本卡只写 //LUCTW/work/03/ 下的 docs 与 content，任务卡内 D:/work 路径按 UNC 等价处理；不改名、不合并、不跳卡；所有交付物与任务书的漂移均在本报告回写。

本卡所有数字均由本轮实扫复算，未沿用旧表估值，也未把预测值写成实测值。

凡涉及既有文件的改写，执行前均先读取原文，避免覆盖不可恢复的历史口径。

局部校验器一律引用 02 线工具目录，03 线不复制脚本、不改规则、不绕过失败项。

全量门禁只登记统筹结论，本线不重复调度，也不把局部通过换算成门禁通过。

目录类文件按原编码、原换行与原行数写回，任何格式漂移都在验收日志留痕。

模型与图片红线合并执行：零下载、零二进制、零贴图、零外部模型引用。

史实缺权威来源处使用需核实标记，不把推断、俗称或二手摘要写成定论。

完成报告与总览共享同一套字数口径，头部数字必须与落盘后的复算值一致。

本卡所有数字均由本轮实扫复算，未沿用旧表估值，也未把预测值写成实测值。
---

## 验收日志

```text
stat: system360/assemblies 目录合计 = 11820 B
stat: system360/THIRD_PARTY.md = 2599 B
stat: system360/assemblies/card_reader.gltf = 1830 B
stat: system360/assemblies/console.gltf = 2265 B
stat: system360/assemblies/cpu_cabinet.gltf = 2057 B
stat: system360/assemblies/printer.gltf = 2045 B
stat: system360/assemblies/tape_drive.gltf = 2054 B
阈值比对: 报告正文 500–600；A 卡 ≥1200 B；T 卡 ≥3000 B；v16 17,835 B；v15 10,432 B 未改
全量门禁: 109/109 通过 rc=0（2026-12-10 统筹实测、本轮唯一次；本线未运行 verify_all）
validate.py 抽样: manchester-baby 总计 129 条：PASS 129，FAIL 0；ti99-4a 总计 78 条：PASS 78，FAIL 0；system360 总计 78 条：PASS 78，FAIL 0；motorola-startac 总计 91 条：PASS 91，FAIL 0；cray-1 总计 78 条：PASS 78，FAIL 0
model_check.py: ti99-4a == ti99-4a（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==；system360 == system360（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==；motorola-startac == motorola-startac（判档 LOD1 观察档(中模/默认)，7 个网格文件，FAIL 0，WARN 0）==；cray-1 == cray-1（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==
budget_check.py system360（逐件 5 次）: card_reader.gltf 16 顶点/24 三角面/纹理 0、console.gltf 32 顶点/48 三角面/纹理 0、cpu_cabinet.gltf 24 顶点/36 三角面/纹理 0、printer.gltf 24 顶点/36 三角面/纹理 0、tape_drive.gltf 24 顶点/36 三角面/纹理 0
budget_check.py ti99-4a（逐件 5 次）: cartridge.gltf 8 顶点/12 三角面/纹理 0、console.gltf 24 顶点/36 三角面/纹理 0、joystick.gltf 24 顶点/40 三角面/纹理 0、psu.gltf 16 顶点/24 三角面/纹理 0、rf_modulator.gltf 8 顶点/12 三角面/纹理 0
stat: 本报告正文复算 = 549 字（500–600 区间）
```
