# TASK-373-O 完成报告

## 一、交付物

`repo/docs/research/小型机工作站图鉴续_373O.md`，27,389 字节（汉字 5,954）。本批 8 台：**Data General Nova（图鉴补强）**、DJS-130 系列、DEC PDP-1、Wang 2200、HP 9000 712、SGI Indigo2、SGI Origin 2000、DEC Alpha。每台两段（史实与定位含关键参数／叙事价值与展陈建议），段末均带【来源；需核实项】，文末附展线关系、去重核对与需核实清单表。

## 二、Nova 补强口径

以 `content/data-general-nova` 真实网格为准，不复述史实结论：L2 精度；六个装配体（whole/chassis/front_panel/cpu_board/memory_backplane/power_supply/io_interface），每件 16 顶点／24 三角面，尺寸与装配位移取自 MESHES.md 与 meta.json；运行时登记 `simh-nova`、介质 tape、`bios_required: false`；输出 `indicator_lamps_0`(mono1) 与 `terminal_0`(text)；输入映射 KEY_L/E/D/ENTER/C/STOP/CLEAR；标注共 47 条（36 role + 11 flow）。三条展陈动线均锚定到具体标注 id（`front_panel_boot`、`core_memory`、`dec_defection` 等），图鉴可直接按锚点展开。

## 三、去重与红线

363-O 八台、368-O 八台与本批无一台重复。Nova 曾在 358-O 以一段落出现，本卡改为产包向补强，已在卷首与展线节两处说明差异；Sun-3 在 358-O 的 Sun 段已覆盖，故不单列，改以 PDP-1 补 DEC 前史；HP 2116 并入 HP 2100 段，不另立条目；CM-5、Paragon、T3D 属超算厅，只在 Origin 2000 的对照展签中以文字提及。全程只写文档，未改 content/jsonl/meta/runtime，未下载、未 allocate、未做 git，统计仅用 py -3.7。

## 四、遗留/未做

1. DJS-130、Wang 2200、HP 9000 712、SGI Indigo2、DEC Alpha 馆内无独立研卡，本卡只给框架定位，全部参数标「需核实」，建议后续补研卡后再进产包。
2. 未建任何网格、运行时与产物；DJS-130 明确不以 Nova 网格「换皮」，待其研卡与面板资料补齐再议。
3. NUMAlink 带宽、Alpha 各代芯片代号、HP 9000 712 具体档位等精确值未核，需厂商文档／可考档案。
4. 未做图鉴 HTML 与画廊落地，未改 348-I 及 353-O、358-O、363-O、368-O 既有文件；本卡所有「需核实」数字在复核前不得进入展签与产包参数。

## 五、漂移回写

任务书点名的 HP 2116、Wang 2200、DJS-130、SGI Indigo2、Sun-3、HP 9000 712、Origin 2000、Alpha 八台中，HP 2116 与 Sun-3 已被前批覆盖（分别为 HP 2100 段、358-O Sun 段），若再单列会造成同机双条目，故剔除；补入馆内有研卡且未写过的 PDP-1，并把 Nova 从「一段史实」升级为「产包向补强」。最终仍为 8 台，其中 Nova 为任务书强制项，位置与口径未漂移，仅替换两台重复候选。
