# TASK-373-S 完成报告

## 一、交付物

1. `\\LUCTW\work\03\repo\docs\research\手机入馆候选推进_373S.md`，**22,423 字节**。
2. 本报告 `\\LUCTW\work\03\repo\docs\TASK-373-S_完成报告.md`。

## 二、完成内容

以 `py -3.7` 只读实扫 `通讯与移动大类_目录_v3.jsonl`（`utf-8-sig`）：306 行解析全成功，103,156 字节，SHA-256 `803dc588…`，done 6 / planned 300，M-MP 171（done 5）、M-PD 69（done 1）、M-PG 40、M-TL 26，M-MP-000172 仍空置，planned 行 device_id 全为 null。

确认 373-B 的 Nokia 5110 回填已五段闭合（目录行 done、device_id `nokia-5110`、六件套齐、包内身份一致、调研稿 hall-phone/10 存在），**已入馆由 5 台增至 6 台，M-MP done 4→5**，并据此更新已入馆表与形态覆盖：6 台中 5 台属直板系，横向翻盖、滑轨滑盖、旋盖、全键盘四类机构 done 仍为 0。

核对去重台账（353-S 被 358-S 全覆盖，故计 358-S 11 + 363-S 12 + 368-S 12 = 35：34 条实扫 planned + 1 条 BlackBerry 850 待补行），从候选池中剔除已产机型与 34 条已登记行，登记下一批 12 台：

- P0（3）：Samsung SGH-D500 `M-MP-000043`、Motorola V70 `M-MP-000042`、BlackBerry 8700 `M-MP-000106`；
- P1（5）：Palm Treo 180 `M-MP-000107`、HTC Wizard `M-MP-000129`、LG Chocolate KG800 `M-MP-000049`、Motorola A1200 `M-MP-000103`、Nokia 3650 `M-MP-000097`；
- P2（4）：Nokia 9500 Communicator `M-MP-000116`、Nokia 6260 `M-MP-000100`、Siemens SX1 `M-MP-000048`、TCL 3188 `M-MP-000078`。

12 个 id 均实扫命中、status=planned、device_id=null、sources=["S63B"]、research_doc=null，与既有 34 条零重复，无编造。单列在途 3 台（StarTAC `M-MP-000027`、Palm III `M-PD-000005`、无行的 BlackBerry 850），新增 6 条待补行（N-Gage、E90、N97、Passport、Galaxy Z Flip、Galaxy Folder 系列，均标需核实），累计待补 17 条，并给出四步链路建议、与 368-S 差异表和结论。

## 三、关键数字

已入馆 6 台；下一批候选 12 台；累计唯一候选 47 条（46 实扫 + 1 待补行），占 M-MP planned 166 的 27.7%，剩余池 120 条。

## 四、漂移回写

1. 任务书「M-MP done 4→5」与「通讯目录 done 6 / planned 300」经实扫均属实。
2. 368-S 的「累计 35 台」拆开后为 34 条实扫行 + 1 条待补行（BlackBerry 850），并非 35 条可直接 allocate；本卡已显式区分，避免后续误当既有行。
3. 368-S 基线「M-MP planned 167」现为 166（5110 转 done），台账余数相应由 132 变为 120。
4. 目录字节与 SHA 与 373-N v7 相同，但 mtime 由 01:27:46 变为 02:04:30，判定为仅时间戳变化、内容无漂移。
5. 368-S 只列 2 台在途，实测 Palm III（口径卡 17 已存在、无包）属同类悬空，本卡补登为 3 台在途。

## 五、遗留/未做

- 未改任何 jsonl、md 目录与 content 包，未产包、未 allocate、未下载任何 ROM/固件/贴图，未做任何 git 操作。
- StarTAC 与 Palm III 仍「有卡无包」，BlackBerry 850 仍「有卡无行」，均需统筹对第四批排期定案；本卡只登记中间态，不代为推进。
- 待补 6 行须由 01 线自 000173 起补行后才可入候选，本卡未分号、未 allocate。
- 12 台新候选全部停在链路第 ① 步（行已存在）与第 ② 步（allocate）之间，产包未启动，本卡不评估素材可得性。
- 形态统计为 `name`+`aliases`+`influence` 文本标注口径，v3 无 `form_factor` 字段，不能读作形态占比；373-J 的机构学推断、机型年份与「首台」类断言仍需外部来源核实。
- 本轮未重复复核换行与指纹细节，直接沿用 373-N v7 的格式结论；临时脚本已清理，未进入 repo。
