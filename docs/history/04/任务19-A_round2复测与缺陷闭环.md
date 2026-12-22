# 任务 19-A（04 线 第 1/2 份）：round_2 复测与缺陷闭环

> 适用账号：04 线。背景：round_1 你线发现两缺陷——DEFECT-M1-ROLLBACK-01（01 线 fake 帧号竞态，已修复）与 DEFECT-M1B-KEYMAP-01（键名契约漂移，01 线 run_profile 已支持对象形态，02 线规范已定稿）。01 线当前三套验收自测全绿。
> 本轮 2 份合计为目标积分；完成本份后继续 19-B。

## 一、任务

执行 round_2 独立复测（作为独立质量线，不轻信 01 线自证），闭环两条 DEFECT，并升级测试执行手册至 v2。

## 二、前置阅读

1. `D:\work\04\repo\docs\design\defects\DEFECT-M1-ROLLBACK-01.md`、`DEFECT-M1B-KEYMAP-01.md`、`defects\INDEX.md`、`rounds\round_1_结论.md`
2. `D:\work\04\repo\docs\design\08_测试执行手册.md`、`09_验收对接01线说明.md`（round_1 依据）
3. `D:\work\01\repo\scripts\m0_check.py`、`m1_check.py`、`m1b_check.py`、`run_profile.py`（修复后版本，复测对象）
4. `D:\work\02\repo\docs\真实包校验报告.md`

## 三、复测范围（录日志，不允许修改 01 线代码）

1. 环境卫生后（清 `%TEMP%\diorama_*.json`）依次运行 m0/m1/m1b，各贴完整日志：
   - m1 重点复核"回滚后第一帧 == 保存点+1"断言连续 2 次通过（竞态修复的统计性复核）；
   - m1b 重点复核 apple-ii 57 键 unknown==0 与首键 {keyboard: KEY_A} 断言。
2. 补测：`run_profile.py` 对五包（baby/eniac/edsac/edvac/apple-ii）的 `--json` 输出键名校验行，确认对象/legacy 双形态无漂移。
3. DEFECT 闭环处置：两报告各自新增"round_2 复测结果"节（复测结论/通过证据/关闭说明），更新 INDEX 状态；如仍失败则按 09 号 §4 提级并写明漏斗影响。

## 四、手册升 v2（交付物，`D:\work\04\repo\docs\design\`）

1. `08_测试执行手册.md` 升 v2：新增加"m2 草案 a~i"落位（引用 01 线 `docs/m2_assert_draft.md` 若已产出）、apple 键名对象化后的 T-025/026 文本更新、每天回归最小集改为 m0+m1b+内容包校验；
2. `09_验收对接01线说明.md` 增补：verify_all.py（若 01 线 16-A 已产出）作为 round_3 的标准执行入口、缺陷提级模板修订。

## 五、消耗条款与验收

- 复测日志全文（三脚本+五包）；DEFECT 两份的 round_2 节成稿；手册 v2 变更点清单；
- 迭代 ≥2 轮（如首次复测发现问题，禁止替 01 线改代码——只记录并提级）。

## 六、完成报告（`docs/design/TASK-19A_完成报告.md`）

1. round_2 结论表（脚本/断言/结果）；2. DEFECT 处置状态；3. 手册 v2 变更清单；4. round_3 建议入口。