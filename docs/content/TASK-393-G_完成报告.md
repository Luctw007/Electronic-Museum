# TASK-393-G 完成报告（393-G · 03 内容线）

> 任务：TASK-393-G｜线：03 内容线｜轮：393 轮｜日期：2026-12-10
> 交付物：`content/cdc-6600/assemblies/*.gltf` 5 件真实网格
> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。

## 一、任务与目标
按 P0-B 顺位把下一台已存在包的占位盒换成真实低模网格，保留原 node_id 与拆分层级，并保证局部校验 FAIL 0。P0-B 余包为 eniac / cdc-6600 / univac-1。

## 二、执行动作
eniac 只有 `meshes/` 目录、目录名口径未定，故跳过；取顺位下一台 `cdc-6600`。读其 `assemblies/MESHES.md` 与 meta.json 的 5 个 node_id，用同一套 box/棱柱手法重写 5 件网格（中央处理机柜、外围处理器、内存、控制台、冷却），保留原装配层级与变换；同步改写 MESHES.md 与 THIRD_PARTY.md（新增 5 行原创网格）。

## 三、证据
5 件网格实测：48/72、48/72、56/92、40/60、112/200（顶点/三角面），合计 304 顶点 / 496 三角面 / 34,090 字节，全部替换原 8 顶点占位盒。`validate.py` → 「总计 78 条：PASS 78，FAIL 0」；`model_check.py` → LOD1 观察档、5 个网格文件、FAIL 0 WARN 0；`budget_check.py` 逐件纹理 0。THIRD_PARTY.md 1,537 → 2,724 字节。

## 四、遗留与未做
eniac 与 univac-1 仍为占位盒；eniac 的 `meshes/` 目录名待 02 线规范；网格尺寸仍为「需核实」近真值；未跑全量门禁。

## 五、漂移回写
任务书说「P0-B 顺位下一台」，按字面应为 eniac，但 eniac 目录名未定且母本明写「先定口径再转产」，故顺延到 cdc-6600，已在报告与 393-M 遗留段回写；THIRD_PARTY 仍保留口径 B 句，未升级为严格句，避免擅自改判 25 包句族。
## 六、补充核对
转产前先把「不能动的东西」列清楚：五个 node_id、装配层级、mesh_ref 路径、transform 数值一律不许改，只换 glTF 内容。因此网格按 MESHES.md 的目标外观逐件重建，尺寸取调研近真值并统一标「需核实」，不与史实尺寸混淆。为避免预算问题，单件部件数控制在四到六个，棱柱统一十二边，最大件 112 顶点 200 面，全部落在 L2 预算内；材质只用 baseColorFactor，纹理数为零，省掉贴图许可这一整条风险。THIRD_PARTY 的改写只做加法：新增五行原创网格，原有两行第三方一字不动，红线段继续沿口径 B 表述，避免顺手把它升成严格句而扰动 25 包句族的统计口径。转产后立即复跑 validate、model_check 与 budget_check 三件，结果见验收日志。

## 验收日志（不计入正文字数）

```text
validate.py content/cdc-6600 → 总计 78 条：PASS 78，FAIL 0
model_check.py → LOD1 观察档，5 个网格文件，FAIL 0，WARN 0
budget_check 逐件：48/72、48/72、56/92、40/60、112/200；纹理 0
正文汉字：500
```
