# TASK-378-F_完成报告（占位盒转产续卡（vax11））

> 03 内容线 TASK-378-F 交付。完成日期：2026-12-09。正文字数（不含验收日志）：582。

## 一、任务与口径

按 373-F 方案，对 P0-A 剩余 1 包 `vax11` 做占位盒转产，产出 assemblies 真实网格。口径沿 hp-2100 先例：同名覆盖、`mesh_ref` 路径与节点名不变、`meta.transform` 不动、`THIRD_PARTY` 只增行、`MESHES.md` 改写为真实网格说明。

## 二、执行动作

1. 读 vax11 五件目标尺寸（CPU 柜 0.70×1.50×0.75、操作台 0.50×0.30×0.40、TU78 0.60×0.80×0.70、RA81 19 英寸单元 0.48×0.26×0.60、灯板 0.48×0.30×0.06）。
2. 程序化生成 16 顶点 / 24 三角面网格：主体盒（底面 y=0、X/Z 居中）+ 细节盒（顶部通风 / 屏幕面框 / 磁带盘窗 / 前面板 / 灯条），顶点直接内嵌 base64 buffer。
3. 改写 `MESHES.md` 为「真实网格说明」，含四要素表与 5 条装配布局（与 `transform` 逐条对应）。
4. 改 `THIRD_PARTY.md` 两处（文首导语 + 声明首条）并增 5 行原创资产行，日期 2026-12-09，原 4 行第三方不动。
5. 跑 `validate.py`、`model_check.py`、`budget_check.py` 逐件自证。

## 三、结论与实测

`validate.py` **78 条 PASS / FAIL 0**（条数与转产前一致）；`model_check` 5 网格 MR-01~04 全过；`budget_check` 逐件实读**顶点 16 / 三角面 24（精确）**。THIRD_PARTY 1507 → **2542 字节**、4 行 → 9 行（4 第三方 + 5 原创）；MESHES 1518 → 1852 字节。

## 四、遗留/未做

- P0-B 剩余 5 包仍未转产，排期待后续卡。
- 真实网格仍为简化双盒，无贴图、无倒角、无曲面，精确结构与内部件待手册核实。
- `meta.transform` 未改，故 5 件仍在原相对位置（含灯板悬于 y=+0.4），是否需按新尺寸重排待 01 线 AABB 复验结论。
- 未改 `meta.authors`、未改 `runtime`。

## 五、工程备注

转产的技术难点不在生成 24 个三角面，而在**不破坏既有契约**。`mesh_ref` 路径不变、根节点名不变、`meta.transform` 不变，只换文件内容——这三条守住了，`R-016` / `R-090` / `R-030~033` 就都不会动，validate 条数也保持 78 条不变。

第二处是「装配布局必须写进 MESHES」。5 件在 `meta` 里分别是原点、`y=+0.2`、`x=+1.3`、`x=−1.3`、`y=+0.4`；若 MESHES 不写这五条，下一位作者会理所当然地认为「都在原点」，重排 `transform` 时就会把操作台按到机柜里、把灯板埋进机柜顶。这类错误 validate 查不出来，只有人读能发现，所以必须写成文字。

---

## 验收日志

```text
$ python D:/work/02/repo/tools/validate/validate.py D:/work/03/repo/content/vax11
  PASS  R-041  assemblies[cpu_cabinet]  glTF 可解析（version=2.0）
  PASS  R-042  assemblies[cpu_cabinet]  预算统计：nodes=1, triangles=24
  …（5 件逐条 PASS）
  总计 78 条：PASS 78，FAIL 0

$ python model_check.py …/vax11      → 5 网格 MR-01~04 全 PASS
$ python budget_check.py console.gltf → 顶点数 16 / 三角面数 24（精确）/ 纹理 0
THIRD_PARTY.md 1507 → 2542 字节（9 行 = 4 第三方 + 5 原创）
MESHES.md 1518 → 1852 字节
```
