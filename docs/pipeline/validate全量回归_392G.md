# validate 全量回归复核 392G（392-G · 管线线）

> MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。本文档按 MIT 许可分发。
>
> 任务：TASK-392-G（02 管线线）。轮：392 轮。日期：2026-12-10。上游母本：`validate全量回归_387G.md`（3824 字节）。
> 定位：滚动 387G，复核 `validate.py` 单包回归，抽样 5 个内容包登记 **FAIL 0**；本轮**按成本军规 #21 不跑全量门禁**、也不跑 regress 全量名单。**只读运行，不改包与校验器。**

## 一、门禁口径说明（不重复调度）

- 全量门禁已由统筹本轮实测一次：`python 01/repo/01/scripts/verify_all.py --daily --cache` → **结果：110/110 通过，rc=0**（2026-12-10）。按成本军规 #21，02 线**严禁再跑**，本卡直接引用并只做局部自证。
- 口径换算：110 = 101 内容包（03 线 41 + 05 线 60）+ 9 非包步。较 387 轮 109 的差额即 `ti99-4a`。
- 本卡不做「逐包全扫」，抽样面 3~5 个包，覆盖计算机 / 移动 / 第四批清单内 / 新收口 / 无模拟器五类。

## 二、抽样实跑（5 包）

命令形态：`python 02/repo/tools/validate/validate.py <包目录>`（工作根 `//LUCTW/work`）。

| 包 | 路径 | 总计 / PASS / FAIL | 说明 |
|---|---|---|---|
| commodore64 | `03/repo/content/commodore64` | **78 / 78 / 0** | 计算机类存量包 |
| nokia-5110 | `03/repo/content/nokia-5110` | **84 / 84 / 0** | 第四批清单内，与 387-G 一致（84） |
| amstrad-cpc464 | `03/repo/content/amstrad-cpc464` | **66 / 66 / 0** | 第四批首包，与 387-G 一致（66） |
| ti99-4a | `03/repo/content/ti99-4a` | **78 / 78 / 0** | 本轮新收口包，反链已回填 |
| motorola-startac | `03/repo/content/motorola-startac` | **91 / 91 / 0** | 无模拟器（media:none）正向样例 |

尾部输出节选（`ti99-4a`，原样）：

```
PASS  R-090  gltf                       glTF 网格节点名与 node_id 对应
PASS  R-091  THIRD_PARTY.md             THIRD_PARTY 行三件套（分档+URL+日期）合法
------------------------------------------------------------------------------
总计 78 条：PASS 78，FAIL 0
```

尾部输出节选（`motorola-startac`，原样）：

```
PASS  R-091  THIRD_PARTY.md             THIRD_PARTY 行三件套（分档+URL+日期）合法
PASS  R-092  runtime.json               media:none 声明字段完备（emulator 已声明、bios_required=false、bios_guide_url=null）
------------------------------------------------------------------------------
总计 91 条：PASS 91，FAIL 0
```

**5 包合计 397 条断言，PASS 397 / FAIL 0。**

## 三、判读

- 抽样零 FAIL，说明 02 侧对台账、契约、复核文档的滚动未触碰校验器与包内容，无副作用；
- 断言条数差异（66~91）源于装配体数量与标注密度，不构成质量差异判据；两脚手架包（49 / 54 条）低于内容包属预期（本轮未抽）；
- `ti99-4a` 78 条与 `commodore64` 78 条同数不同构成，属巧合，不作为模板一致性证据；
- 无模拟器包（`motorola-startac` 91 条）比普通内容包多出 R-092 类断言，属「声明完备性加检」，非额外门槛。

## 四、遗留与下轮复测项

- 脚手架包（manchester-baby / test-device）长期在 regress 名单内，是否纳入门禁或标注为样例属统筹口径，本卡只登记不改清单；
- 0.3 schema 仍无真实用例包（392-J），抽样无法覆盖 0.3 新增字段；
- 本卡**未跑** regress 全量（103 包）与门禁（110 步），故「全量 FAIL 0」结论以统筹实测 110/110 为准，本卡只提供抽样旁证；
- 下轮复测项：①抽样面是否需加入 05 线包（本轮 5 包全在 03 线）；②若 388-G system360 转产落地，须补抽 system360；③断言条数是否出现异常下降（<50 视为装配体缺失信号）。
