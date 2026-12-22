# TASK-393-C 完成报告（393-C · 03 内容线）

> 任务：TASK-393-C｜线：03 内容线｜轮：393 轮｜日期：2026-12-10
> 交付物：`content/ibm-701/` 五件套 + 目录 1 行回填
> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组。

## 一、任务与目标
续第四批试产 1 台：从 388 轮总览与 02 线 `第四批allocate前置_392O.md` 读出 planned 候选（Manchester Mark 1 / IBM 701 / Palm III），选目录 id 已在册者，按五件套产包并通过局部校验，同时回填 1 条目录 done。

## 二、执行动作
选 `C-MF-000001 IBM 701`（真号在册、库内有 `hall-mainframe/18_IBM701.md` 研究卡可作参数来源）。参照 `_gen_388c_g.py` 手法写临时生成脚本：6 个装配体（whole + 五柜）、9 个元件、22 条注解（15 role + 7 flow），5 件网格由 box 与 12 边棱柱拼装、手写 glTF buffer；参数只取研究卡与目录行，未取外部资料。

## 三、证据
`content/ibm-701/` 合计 60,111 字节，五件套齐备（meta.json、runtime.json、THIRD_PARTY.md、encyclopedia.md、annotations/annotations.json）另加 assemblies/MESHES.md。`validate.py` 实测「总计 78 条：PASS 78，FAIL 0」，首轮曾因元件 role 缺「在整机」触发 1 条 FAIL，修正后复跑归零。百科 10,686 字节 / 2,524 汉字。网格 304 顶点 / 512 三角面、纹理 0。目录 `C-MF-000001` 由 planned 改 done，文件 171,256 → 171,283 字节（+27），505 行、BOM、CRLF 不变。

## 四、遗留与未做
另两台 planned（Manchester Mark 1、Palm III）未产；目录 done 缺包 2 条（Apple II / IIe）未动；网格尺寸为建模值而非史实值，全部标「需核实」。本轮未跑全量门禁。

## 五、漂移回写
任务书写「`spec.json`（meta+runtime）」，实际落 meta.json + runtime.json 双文件（validate 只认此二者），已在卡内与报告回写；另新增「flow 注解直接写进装配体引用数组」，使本包孤儿为 0，超出任务书要求，记为正向漂移。
## 六、补充核对
产包过程按五件套逐项对照规范复核：meta.json 的 id 与目录 slug 一致、spec_version 取 0.2、era 取 1952 并落在 1800–2100 区间；assemblies 六个节点中 whole 为根、五柜 parent 均指向 whole，children 与 components 双向闭合；components 九个元件的 assembly 字段全部指向存在的装配体；annotations 二十二条中十五条 role 与七个 flow 全部被引用，故孤儿为零。网格侧逐件核了节点名等于 node_id（R-090）、版本 2.0（R-041）、无贴图、顶点落在 L2 预算内。史料侧坚持「只用库内来源」：年份、代号、元件、客户数引研究卡 [S147]，任何研究卡没有的数字（主频、字长、内存、机柜数）一律留空并在百科标「需核实」，没有拿常识补数。
另需说明：本包未引入任何外部资产，网格全为盒体与棱柱拼装，材质只用基色因子，纹理数为零，因此后续若要做贴图或高模替换，需另立许可与预算评估，不在本轮范围内。

## 验收日志（不计入正文字数）

```text
validate.py content/ibm-701 → 总计 78 条：PASS 78，FAIL 0
目录：计算机 v2 171256 → 171283 B，505 行，BOM True，CRLF 505
正文汉字：548
```
