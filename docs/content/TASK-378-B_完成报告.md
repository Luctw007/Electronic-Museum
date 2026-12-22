# TASK-378-B_完成报告（第四批产包续卡（Osborne 1））

> 03 内容线 TASK-378-B 交付。完成日期：2026-12-09。正文字数（不含验收日志）：590。

## 一、任务与口径

续第四批下一台试产。按 02 线 allocate 前置清单选型，本轮产 `osborne-1`（目录 C-PC-000115），五件套过闸，并回填目录 1 条。口径依 `30_Osborne1产包口径卡.md`：`emulator=none`、`media_hint=floppy`、sinks=`internal_crt`+`speaker`、6 件 glTF + `whole`、annotations ≥30 且 flow ≥10。

## 二、执行动作

1. 以 `nokia-5110` 六件套骨架为参照，按口径卡派生 7 装配（`whole` + `case`/`crt`/`keyboard`/`floppy_drives`/`motherboard`/`power_supply`）+ 17 元件。
2. 生成 6 个占位盒 glTF（8 顶点 / 12 三角面），逐件 `materials` 用不同底色区分部件。
3. 写 `encyclopedia.md` 十一节，含「奥斯本效应」独立一节；`THIRD_PARTY` 红线段用口径 A 严格句（不下载、不随附、不内置 + 用户自备）。
4. 回填目录：`status=planned→done`、`device_id=null→osborne-1`、`research_doc=null→hall-personal-batch2/20_Osborne1.md`，保留 BOM 与 CRLF。
5. 跑 `validate.py` 与汉字统计自证。

## 三、结论与实测

`validate.py` **84 条 PASS / FAIL 0**；百科 **2988 汉字**（门槛 2500）；annotations 34 条（24 role + 10 flow）；6 glTF 各 8 顶点 / 12 三角面；`meta.json` 14961 B。目录回填仅 +37 字节，除目标行外零改动，`C-PC-000115` 已从 planned 转 done，第四批 done 由 34 增至 35。

## 四、遗留/未做

- 6 个 glTF 仍为占位盒，真实网格待后续转产卡（参照 378-F 范式）。
- 第四批剩余 4 台（StarTAC / Manchester Mark 1 / IBM 701 / TI-99/4A / Palm III 中未产者）仍待产。
- 口径卡「Palm III 卡标 7 件 vs 列 8 节点」的件数分歧与本包无关，继续登记。
- `runtime` 未设模拟器后端，属主动选择（口径卡定 none）。

## 五、工程备注

本包的三个易错点都在「形态」而非「字段」。第一，装配数与 glTF 数不同：7 个装配里 `whole` 只做汇总、不带 `mesh_ref`，故只有 6 个 glTF，若把整机也算一件，`R-090` 会因为找不到同名 node 而 FAIL。第二，折叠铰链是这类机器的形态核心，若只在 `keyboard` 的 role 里写「可折叠」而不立 `fold_hinge` 元件，拆解层就丢掉了「luggable 为什么能提走」这一层。第三，`media_hint` 必须是 `floppy` 而不是 `disk`，双软驱是这套设计的标志。

另有两处按口径卡而非母本执行：`category` 写 `personal-computer`（与 atari-800 等同族一致，不写 `computer`）；`input_map` 增加 `drive_a_select` / `drive_b_select` 两个动作，专用于双盘切换演示。role 逐条含「在整机」、27–74 字，规避 `R-061` / `R-062`。

---

## 验收日志

```text
$ python D:/work/02/repo/tools/validate/validate.py D:/work/03/repo/content/osborne-1
  PASS  R-090  gltf   glTF 网格节点名与 node_id 对应
  PASS  R-091  THIRD_PARTY.md  THIRD_PARTY 行三件套（分档+URL+日期）合法
  ------------------------------------------------------------------------------
  总计 84 条：PASS 84，FAIL 0

百科汉字：2988    annotations：34（role 24 / flow 10）
文件：meta.json 14961 / encyclopedia.md 12584 / runtime.json 1231 / THIRD_PARTY.md 2374
目录回填：C-PC-000115  status planned→done  device_id null→osborne-1  (+37 字节)
```
