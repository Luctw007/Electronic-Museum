# TASK-376-F 完成报告

> 对应任务书：`01/任务376-F_启动自检扩展复核卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/启动自检扩展复核_376F.md`（新增，1790 字节）
- [x] 本报告

## 二、执行过程

1. 跑 `python 01/scripts/gd_symbol_check.py`，取完整尾部汇总与逐文件节选。
2. 核对五项指标：扫描 17 文件、符号池 funcs 186 / signals 8、MISS 0、已知缺口 KG 0，与 371-F 完全相同。
3. 抽查三条关键断言：inspect_controller.gd 的 get_current_device / get_depth_level / get_node_role 三个 has_method 均 [OK]；startup_check.gd funcs=7；portal_hub.gd funcs=12、narr_tour_controller.gd funcs=10。
4. 判断本轮改动是否影响引擎侧：376-B、376-C 只动 gateway.py、slot_loader.py、simh_nova.py，未触碰 godot/scripts/ 任何 .gd 文件，符号池零增减属预期结果而非偶然。

## 三、验收结论

启动自检扩展 MISS 0 / FAIL 0 维持，17 文件 / 186 funcs / 8 signals / KG 0 与 371-F 完全一致，说明本轮改动边界干净、未波及引擎侧调用契约。新增的 indicator_lamps 只是后端输出 sink，不改变 gd 符号池，前端按 sink 订阅的实现归 04 线，本线不越界。

符号池零增减是有意结果而非巧合：本轮改动全在 Python 侧，引擎脚本文本未动，若出现增减反而说明改错了层。

## 四、自证

尾部「汇总：17 文件；符号池 funcs 186 / signals 8；MISS 0；已知缺口 KG 0」、rc=0；文档 1790 字节；同比表逐项列出与 371-F 的对照。

## 五、遗留 / 未做

无未做项。本轮未新增 gd 断言（无需新增：符号池无变化），也未做 Godot 实机首验（用户叫停安装，沿用静态交付 + 符号自检口径）。另：gd_naming_check 与 gd_symbol_check 是两个脚本，前者查节点命名、后者查符号池，本卡只跑后者，与 371-F 口径一致。该脚本不依赖引擎运行，纯静态解析 .gd 文本。

## 六、与任务书的漂移与红线

无漂移。任务书只要求局部 gd 结果与字节数，实际附逐文件节选与五项同比表，属增强。红线：未改任何 .gd 文件；未安装 Godot；未下载资源。

## 验收日志

命令：`python 01/scripts/gd_symbol_check.py`（节选）

```
== inspect_controller.gd  [inspect_controller] funcs=21 signals=1
   [OK] has_method get_current_device → 存在
   [OK] has_method get_depth_level → 存在
   [OK] has_method get_node_role → 存在
== startup_check.gd       [startup_check] funcs=7 signals=0
汇总：17 文件；符号池 funcs 186 / signals 8；MISS 0；已知缺口 KG 0
RC=0
```
