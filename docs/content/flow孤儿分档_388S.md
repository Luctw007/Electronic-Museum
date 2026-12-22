# flow 孤儿分档（388-S）

> 03 线 TASK-388-S 交付。完成日期：2026-12-10。任务卡题名为「218 条 flow 孤儿分档卡」，本轮实扫为 **27 包 / 223 条**（383 基线 26 包 / 218 条 + `ti99-4a` 1 包 / 5 条）。按「可回填 / 待改包 / 维持登记」三档归类，产出逐包清单。本卡只分档、只登记；不改任何 `annotations.json`、不改 jsonl、不下载、不做 git。全量门禁只引用统筹实测 109/109 通过 rc=0（统筹实测、本轮唯一次）。本文件实测 5275 字节。

## 一、判定口径

| 档 | 规则 | 动作 |
|---|---|---|
| 可回填 | 孤儿 ≤8 且 target 全部有效 | 把 flow id 写进 target 对应装配体/元件 `annotations` 数组，参考 nokia-5110 / osborne-1 / motorola-startac 三包范式 |
| 待改包 | 孤儿 9–10，或包涉及占位盒转产 / `meshes/` 目录名差异 | 先定包结构与目录名，再批量回填，避免改完又因转产返工 |
| 维持登记 | 孤儿 ≥11，多为整机级叙事 flow | 暂列全局 flow，待展呈层支持「非部件级」引用后统一回收 |

**实扫校验**：223 条孤儿的 `target` 全部存在于各自包的装配体/元件 id 中，故问题不是「目标不存在」，而是「引用数组未写入」。

## 二、三档汇总

| 档 | 包数 | 条数 |
|---|---|---|
| 可回填 | 16 | 112 |
| 待改包 | 7 | 67 |
| 维持登记 | 4 | 44 |
| **合计** | **27** | **223** |

## 三、逐包分档清单（27 行）

| 包 | 孤儿 | target 有效 | 档 | 处置 |
|---|---:|---:|---|---|
| altair-8800 | 11 | 11 | 维持登记 | 叙事型全局 flow，待展呈层支持全局引用后再回收 |
| amiga-1000 | 10 | 10 | 待改包 | 先确认包结构/目录名或转产状态，再批量写回 target 装配体 |
| amiga500 | 6 | 6 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| atari-st | 6 | 6 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| bbcmicro | 8 | 8 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| cdc-6600 | 10 | 10 | 待改包 | 先确认包结构/目录名或转产状态，再批量写回 target 装配体 |
| commodore64 | 8 | 8 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| cray-1 | 10 | 10 | 待改包 | 先确认包结构/目录名或转产状态，再批量写回 target 装配体 |
| data-general-nova | 11 | 11 | 维持登记 | 叙事型全局 flow，待展呈层支持全局引用后再回收 |
| dynatac-8000x | 8 | 8 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| edsac | 7 | 7 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| edvac | 9 | 9 | 待改包 | 先确认包结构/目录名或转产状态，再批量写回 target 装配体 |
| hp-2100 | 11 | 11 | 维持登记 | 叙事型全局 flow，待展呈层支持全局引用后再回收 |
| iphone | 7 | 7 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| macintosh128k | 6 | 6 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| next | 9 | 9 | 待改包 | 先确认包结构/目录名或转产状态，再批量写回 target 装配体 |
| palm-pilot | 7 | 7 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| pdp11 | 8 | 8 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| pet2001 | 5 | 5 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| sparcstation-1 | 10 | 10 | 待改包 | 先确认包结构/目录名或转产状态，再批量写回 target 装配体 |
| system360 | 9 | 9 | 待改包 | 先确认包结构/目录名或转产状态，再批量写回 target 装配体 |
| ti99-4a | 5 | 5 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| trs80-model1 | 8 | 8 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| univac-1 | 11 | 11 | 维持登记 | 叙事型全局 flow，待展呈层支持全局引用后再回收 |
| vax11 | 8 | 8 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| x68000 | 7 | 7 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |
| zx-spectrum | 8 | 8 | 可回填 | target 均有效，可把 flow id 写入对应装配体 annotations 数组 |

## 四、漂移与边界

任务书写 218 条，实扫 223 条；多出的 5 条全部来自 `ti99-4a`（388-C 试产包）。388-M v10 与 388-T 均引用本实扫值，不再沿用 218。三档只是处置顺序，不代表已经修包；本轮 0 个 `annotations.json` 被改写，223 条须单开整改卡分批处理。

## 五、验收节选

```text
实扫：41 包 / annotations 1475（role 1042 / flow 426 / anim 7）
孤儿：27 包 / 223 条；target 有效 223/223
档位：可回填 16 包 112 条；待改包 7 包 67 条；维持登记 4 包 44 条
```

## 六、边界声明

不下载、不改包、不运行全量门禁、不做 git；所有条数为本轮 Python 实扫。
