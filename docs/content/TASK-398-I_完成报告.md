# TASK-398-I 完成报告（398-I · 03 内容线）

> 任务：TASK-398-I｜线：03 内容线｜轮：398 轮｜日期：2026-12-24
> 交付物：`docs/content/398I_目录回填说明v12.md`
> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。

## 一、任务与目标
续第五/六批 planned→done 回填说明。前置实读 `393H_目录回填说明v11.md`（母本，2,101 B 级，回填 IBM 701 1 条）。本卡属文档类交付，只登记回填计数与字节差，不承担回填执行。

## 二、执行动作
本轮唯一回填由 398-D 的 `manchester-mark-1` 触发（`C-EC-000011`）。按 v11 口径「只登记、不擅自改 jsonl」：实扫 `计算机大类_目录_v2.jsonl`，复核回填后的 done/planned 计数、字节差、BOM/CRLF 与逐行 json 合法性，产出 v12 说明卡，并做「有包无 done 行」「done 无包」复扫。回填本身（planned→done 及 device_id/research_doc 最小替换）由 398-D 授权执行，本卡只复核与登记。

## 三、证据
交付物 3,437 字节。回填计数节选：「#1 C-EC-000011 Manchester Mark 1｜planned→done；device_id→manchester-mark-1；research_doc→hall-mainframe/17_ManchesterMark1.md｜398-D｜总计 80 条 PASS 80 FAIL 0」。字节复算：计算机 v2 171,283 → 171,329（+46），505 行、BOM True、CRLF 505 对不变；done 38 / planned 467（原 37 / 468）；通讯 v3 306 行未动；逐行 json.loads 0 错误。合计 811 行、done 45 / planned 766。

## 四、遗留与未做
Palm III 仍无包、不回填；2 条 done 缺包（Apple II / IIe）未动；BlackBerry 850 仍无目录行（第 11 轮挂起）；本卡未改 jsonl（唯一 1 行由 398-D 授权执行）、未 allocate、未做 git、未跑全量门禁。下轮复测项照 v11 惯例四条写全：Palm III 是否产包、2 条缺包是否裁定、850 是否补录、done 是否由 45 继续增长。

## 五、漂移回写
任务书只写「续回填」，未点名机型；本卡回填对象由 393-H 的 C-MF 段（大型机）推进到 C-EC 段（早期计算机），是首个 C-EC 回填行，属正向漂移并在卡内回写。另任务书母本为 v11（393-H），本卡另存为 v12 而不改 v11 原文，与索引类卡「另存不改原文」口径一致。

## 六、补充核对
复扫 43 个内容包确认 `manchester-mark-1` 是唯一「有包且目录 planned」候选，回填后复扫为 0；字节增量 +46 与最小字段替换口径一致（仅 status/device_id/research_doc 三处），未重排键序、未重写整文件，故 505 行与末行空行口径均不变。另按 v11 惯例复核「done 无包」仍为 2 条（Apple II / IIe）、「有包无 done 行」为 0，二者均未因本轮回填发生漂移；v12 另存而不改 v11 原文，字节与内容互不覆盖。

## 验收日志（不计入正文字数）

```text
398I_目录回填说明v12.md = 3437 B；回填 1 条（C-EC-000011）；计算机 v2 171283 → 171329 B，505 行
```
