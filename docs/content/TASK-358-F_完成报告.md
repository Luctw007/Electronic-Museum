# TASK-358-F 完成报告（358-F · 03 内容线）

## 一、交付物清单

1. `content/pdp11/assemblies/` 5 个 glTF 从占位盒替换为**原创真实网格**（每文件 16 顶点 / 24 三角面，主体盒 + 细节盒，PDP-11/70 近似尺寸，米制 Y-up）：console、cpu_cabinet、disk_rk05、tape_tu10、unibus_rack。
2. `content/pdp11/meta.json` 装配布局更新（transform 按真实外形重排，见 §三）。
3. `content/pdp11/assemblies/MESHES.md` 更新为真实网格说明（逐件尺寸 + 装配布局）。
4. `content/pdp11/THIRD_PARTY.md` 增 5 行原创网格登记（许可分档「原创」）。
5. 本报告。

## 二、验收证据

```text
python D:/work/02/repo/tools/validate/validate.py D:/work/03/repo/content/pdp11
总计 78 条：PASS 78，FAIL 0；VAL_RC=0
python D:/work/02/repo/tools/validate/model_check.py D:/work/03/repo/content/pdp11
5 网格 MR-01~04 全 PASS（根节点 name=node_id、三角面 24≤20000、无贴图合规、扩展白名单）；MODEL_RC=0
```

## 三、执行要点

- **选包依据**：348-O 方案 §2.7 第 1 波「pdp8 → pdp11」，353-F 已完成 pdp8，本轮顺位转产 **pdp11**（P0-A 第 1 顺位，5 件）。
- **尺寸口径**：逐件按 348-O §2.1 目标尺寸（console≈0.6×0.3 m、cpu_cabinet≈0.6×1.6 m、RK05≈0.48×0.26 m、TU10≈0.48×0.66 m、Unibus≈0.48×0.6 m），全部标「需核实」。
- **装配布局**：cpu_cabinet 居原点（y=+0.8）；console 前置于 z=+0.75；disk_rk05 与 tape_tu10 左侧机架位（x=−0.55，磁带机叠于磁盘组上）；unibus_rack 右侧（x=+0.55）。
- **原创性**：网格全部由 03 线程序化生成（主体盒+细节盒），无任何第三方资产；未下载任何模型/贴图/图片。

## 四、与任务书的漂移

- 任务书 §三只写「content/（1 包 assemblies，新增）」，未点名包与件数。本卡按 348-O 转产方案选定 pdp11（第 1 波顺位），5 件 glTF 为「替换」而非「新增」（占位盒同名覆盖，G5 口径）；已在报告回写。
- 任务书验收要求「validate FAIL 0」：达标（78/78 PASS），另补 model_check 全过。

## 五、遗留/未做

1. P0-A 其余 4 包（altair-8800、data-general-nova、hp-2100、vax11）与 P0-B 5 包转产未做——按 348-O 排期待后续产包线继续。
2. pdp11 五件尺寸为调研近真值（标「需核实」），DEC 手册与存世实机复核未做。
3. 01 侧 AABB 拾取复验（换网格后点选/高亮命中）由 01 线执行，本线未触碰 01 线文件。
4. 门禁收口（verify_all/sync/镜像）由统筹负责，本卡未做任何 git/镜像操作。
