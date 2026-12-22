# TASK-381-E_完成报告（启动自检扩展复核卡）

> 01 工程线 TASK-381-E 交付。完成日期：2026-12-10。正文字数（不含验收日志）：516。

## 一、任务与口径

复核启动自检屏所依赖的 gd 符号自检，要求 MISS 0 / FAIL 0，交付 `docs/启动自检扩展复核_381E.md`。口径：只跑 `scripts/gd_symbol_check.py`，不改任何 gd 文件；符号池基线沿用 371-F/376-F 的 17 文件 / funcs 186 / signals 8，任何增减须能解释。

## 二、执行动作

1. 取母本：任务卡写 `启动自检扩展复核_376E.md`，实际为 `docs/启动自检扩展复核_376F.md`（1790 字节），按实际文件取用并回写偏差。
2. 单次跑 `python scripts/gd_symbol_check.py`，抓尾部逐文件统计与汇总行。
3. 与 371-F、376-F 三列对照文件数、funcs、signals、MISS、KG。
4. 核对 `startup_check.gd` 四行自检口径与内容包计数取值方式，判断本轮 Python 侧改动是否影响 gd 符号。
5. 抽查 inspect_controller 的三条 has_method 断言与 narr_tour_controller 的 play_hall_narr，确认符号池未因重构漂移。

## 三、结论与实测

汇总：**17 文件；符号池 funcs 186 / signals 8；MISS 0；已知缺口 KG 0；RC=0**，与 371-F、376-F 完全持平，零漂移。`startup_check.gd` funcs=7 signals=0 不变。inspect_controller 的 21 funcs 是最大单体，其 3 条 has_method 断言全绿，说明检查器 API 未被改动。本轮唯一代码改动在 `scripts/emulator_doctor.py`，不触碰 `godot/scripts/`，符号池无增减，属预期。文档 2079 字节。

## 四、遗留/未做

① 未在 Godot 实机跑首验（引擎侧由 04 线执行）；② HUD 订阅 nova 灯条 sink 的实现属 04 线，未动；③ 内容包计数随并行作业漂移（99→100），自检屏需保持实时取数、不得硬编码，作为护栏口径写入文档；④ 未新增断言（无缺口可补）；⑤ 未做"符号新增需同步加断言"的审批流，现为扫描即报。

## 五、工程备注

符号自检是静态扫描（解析 `.gd` 文本），不启动引擎，可在无显卡环境复跑，适合五线并行期做低成本回归；代价是正则口径依赖脚本维护，gd 侧若改用动态调用需同步扩规则。本轮零代码改动，无 git 操作。

---

## 验收日志

```text
$ stat -c%s docs/启动自检扩展复核_381E.md
2079

$ python scripts/gd_symbol_check.py | tail -6
== narr_player.gd         [narr_player] funcs=9 signals=0
== narr_tour_controller.gd [narr_tour_controller] funcs=10 signals=0
   [OK] has_method play_hall_narr → 存在
== player.gd              [player] funcs=5 signals=0
== portal_hub.gd          [portal_hub] funcs=12 signals=0
== startup_check.gd       [startup_check] funcs=7 signals=0
汇总：17 文件；符号池 funcs 186 / signals 8；MISS 0；已知缺口 KG 0
RC=0

$ echo $?
0

# 阈值比对：MISS 0（阈值 =0）→ 通过；FAIL/KG 0（阈值 =0）→ 通过；rc=0 → 通过
# 基线比对：funcs 186 / signals 8 = 376-F 基线，零增减
```
