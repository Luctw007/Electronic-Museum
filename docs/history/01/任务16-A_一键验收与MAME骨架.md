# 任务 16-A（01 线 第 1/2 份）：一键全量验收 + mame_apple2 后端骨架

> 适用账号：01 线。前置：TASK-11 完成、04 线 round_1 两缺陷已由 01 线修复（三套验收全绿）。
> 本轮 2 份合计为目标积分；完成本份后继续 16-B。**代码必须真实运行并贴日志。**

## 一、任务

1. 建"一键全量验收"脚本，把 01 线三套验收 + 02 线内容包校验串成单命令门禁（供 04 线回归与日常开发）；
2. 按 05 线 14-A《MAME接入预研》的映射设计，产出 `mame_apple2.py` 后端骨架（不接真实二进制也能被网关注册、优雅降级）与 m2 里程碑断言草案。

## 二、前置阅读

1. `D:\work\01\repo\scripts\m0_check.py`、`m1_check.py`、`m1b_check.py`（已全绿基线）
2. `D:\work\01\repo\gw\gateway.py`（EMULATORS 注册表）、PROTOCOL.md §10、`gw\emulators\base.py`、`fake_emulator.py`
3. `D:\work\05\repo\docs\research\apple-ii\13_MAME接入预研.md`（三层消息流与协议映射表）
4. `D:\work\02\repo\tools\validate\validate.py`（作为子进程调用，不复制）

## 三、交付物（`D:\work\01\repo\` 下，完整代码）

1. **`scripts/verify_all.py`（≥250 行，纯 stdlib）**：
   - 顺序执行 m0_check → m1_check → m1b_check（同解释器子进程，各自默认端口）；
   - 再对全部内容包跑 02 线校验器：`D:\work\03\repo\content\{manchester-baby,eniac,edsac,edvac}` 与 `D:\work\05\repo\content\apple-ii`，解析"总计/FAIL N"输出；
   - 汇总表：每项 PASS/FAIL + 关键失败行摘录；任何一项失败 → 退出码 1；`--only <m0|m1|m1b|pkg>` 过滤；
   - 把 04 线 08 号手册的"每天回归最小集"映射进 `--daily` 模式（m0+m1b+pkg 子集）。
2. **`gw/emulators/mame_apple2.py`（≥200 行，骨架）**：
   - 继承 BackendBase；start 配置解析（machine=apple2、media 路径、分辨率）、状态机占位（starting/running 需 MAME 二进制）；
   - 无二进制时：发 `error(EMULATOR_BINARY_MISSING)` 后退出（与网关注册表配合：`mame-apple2` 条目 + `binary_env`/`binary_hint`，二进制放 `third_party/mame/`）；
   - 按 14-A 映射表写好 `_translate_input`/`_translate_frame` 的函数骨架与注释（Lua 端口接入点），M2.1 画面/音频、M2.2 输入、M2.3 存档三步注释性切分；
   - 单元自测 main：`--help` 与"无二进制路径 → 错误码"路径可跑。
3. **`docs/m2_assert_draft.md`（≥1200 字）**：m2a_check 三里程碑断言清单（画面：启动后 ≥5 帧尺寸 rgba8 正确；输入：key_a 注入→回显；存档：save/load 帧号语义），fake 先行、真实 MAME 后替换的切换点。

## 四、消耗条款

- verify_all.py 实跑全绿日志原文；`--only pkg` 对 5 包输出粘贴；
- mame_apple2.py 的自测路径运行日志；py_compile 全过；
- 至少 2 轮迭代记录（含发现的问题与修复）。

## 五、完成报告（`docs/TASK-16A_完成报告.md`）

1. 行数统计；2. verify_all 全量日志（汇总表段）；3. 骨架设计决策与 14-A 映射表对照；4. 待验证清单（真实 MAME 接入前不可验证项）；5. 开放问题。