# 348B_eniac 百科汉字补强整改记录

> 卡号：348-B（03 内容线）；整改对象：`D:\work\03\repo\content\eniac\encyclopedia.md`；唯一允许改写该包文件的卡。整改日期：2026-12-06。

## 一、整改前后汉字数对比

| 项目 | 汉字数 | 基准 | 结论 |
|---|---|---|---|
| 整改前（343-L 实测） | 2,289 | ≥2,500 | 不达标，差 211 字 |
| 整改后（本卡实测） | 2,643 | ≥2,500 | 达标，超出 143 字 |
| 净增 | +354 | — | — |

实测命令与输出：

```
$t = Get-Content -Raw 'D:\work\03\repo\content\eniac\encyclopedia.md'; ([regex]::Matches($t, '[\u4e00-\u9fff]')).Count
整改前：2289
整改后：2643
```

## 二、新增段落清单（逐段来源标注）

新增一节「它在计算机谱系里的位置」，插于「它的结局与遗产」与「一句话总结」之间，共 3 段：

| 序号 | 新增段落要点 | 来源标注 |
|---|---|---|
| 1 | 与 ABC、哈佛 Mark I、Zuse Z3 的代际比较，归纳 ENIAC「全电子、通用、并行」三点独特性 | [S02][S22] |
| 2 | 说明无存储程序、20 个累加器兼作暂存的架构局限，以及 EDVAC 的转向 | [S22][S26] |
| 3 | 可插拔面板与早期排障流程带来的「可维护性」遗产；故障率具体统计数字标注「需核实」 | [S22]（统计数字需核实） |

- 全部新增事实均转述自既有证据索引 [S01]/[S02]/[S22]/[S26]，未引入新来源、未照搬原文。
- 未改动 meta.json、annotations、THIRD_PARTY.md；未改动原有一句话、参数表、FAQ、词典与参考来源段。

## 三、validate 复跑日志

命令：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\eniac`

```
PASS  R-089  meta.era                   未填 era（可选）
PASS  R-090  gltf                       glTF 网格节点名与 node_id 对应
PASS  R-091  THIRD_PARTY.md             THIRD_PARTY 行三件套（分档+URL+日期）合法
PASS  R-092  runtime.json               media:none 声明字段完备（emulator 已声明、bios_required=false、bios_guide_url=null）
------------------------------------------------------------------------------
总计 93 条：PASS 93，FAIL 0
```

结论：**FAIL 0**，整改未破坏包结构。

## 四、边界与遗留

- 本卡只改 eniac 包 encyclopedia.md 一个文件，符合任务书边界。
- 汉字数 2,643 已超基准，无需二次补写；后续若 348-M 复跑仍判不达标，归 348-M 登记，不在本卡处理。
