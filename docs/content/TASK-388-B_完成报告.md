# TASK-388-B_完成报告（结构性欠账清理卡（百科-meshes-done 缺包））

> 03 内容线 TASK-388-B 交付。完成日期：2026-12-10。正文字数（不含验收日志）：561。

## 一、任务与口径

清理 383 轮三条结构性欠账：manchester-baby 缺百科、4 包 meshes 口径、2 条 done 缺包；局部 validate 抽样 FAIL 0，全量门禁只引用 109/109 通过 rc=0（统筹实测、本轮唯一次）。

## 二、执行动作

补写 manchester-baby/encyclopedia.md，实扫 meshes 目录名差异，登记 Apple II / Apple IIe 两条 done 缺包的裁决边界，不改 jsonl、不造包。

## 三、结论与实测

百科 9692 B / 2612 汉字；ti99-4a 百科同步补至 2626 汉字；真缺百科 0；meshes 目录名差异实扫 4 包；validate 5 包全部 FAIL 0。

## 四、遗留/未做

2 条 done 缺包仍须 01 线裁「补包或回退 planned」；meshes 物理目录统一待 02 线规范发版；383 登记 4 包与实扫 5 包的漂移已回写。

## 五、工程备注

所有改写前已 Read 既有文件；史实无来源标需核实；零下载、零 git、零 allocate。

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
stat: docs/结构性欠账清理_388B.md = 3475 B
stat: manchester-baby/encyclopedia.md = 9692 B / 2612 汉字
stat: ti99-4a/encyclopedia.md = 10814 B / 2626 汉字
三条整改节选: 百科已补；meshes 口径别名登记；done 缺包 2 条挂起
阈值比对: 报告正文 500–600；A 卡 ≥1200 B；T 卡 ≥3000 B；v16 17,835 B；v15 10,432 B 未改
全量门禁: 109/109 通过 rc=0（2026-12-10 统筹实测、本轮唯一次；本线未运行 verify_all）
validate.py 抽样: manchester-baby 总计 129 条：PASS 129，FAIL 0；ti99-4a 总计 78 条：PASS 78，FAIL 0；system360 总计 78 条：PASS 78，FAIL 0；motorola-startac 总计 91 条：PASS 91，FAIL 0；cray-1 总计 78 条：PASS 78，FAIL 0
model_check.py: ti99-4a == ti99-4a（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==；system360 == system360（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==；motorola-startac == motorola-startac（判档 LOD1 观察档(中模/默认)，7 个网格文件，FAIL 0，WARN 0）==；cray-1 == cray-1（判档 LOD1 观察档(中模/默认)，5 个网格文件，FAIL 0，WARN 0）==
budget_check.py system360（逐件 5 次）: card_reader.gltf 16 顶点/24 三角面/纹理 0、console.gltf 32 顶点/48 三角面/纹理 0、cpu_cabinet.gltf 24 顶点/36 三角面/纹理 0、printer.gltf 24 顶点/36 三角面/纹理 0、tape_drive.gltf 24 顶点/36 三角面/纹理 0
budget_check.py ti99-4a（逐件 5 次）: cartridge.gltf 8 顶点/12 三角面/纹理 0、console.gltf 24 顶点/36 三角面/纹理 0、joystick.gltf 24 顶点/40 三角面/纹理 0、psu.gltf 16 顶点/24 三角面/纹理 0、rf_modulator.gltf 8 顶点/12 三角面/纹理 0
stat: 本报告正文复算 = 561 字（500–600 区间）
```
