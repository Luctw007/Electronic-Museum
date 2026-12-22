# TASK-342-F 完成报告

## 一、任务
在 validate.py 增加一条断言：runtime/meta 中声明 `media: none` 或「无介质」的包必须存在对应声明字段（对齐 dial-up-modem 先例）。改后跑测试套件 FAIL 0。

## 二、交付物
修改 `D:\work\02\repo\tools\validate\validate.py`（本卡唯一允许改的 .py）：
- 新增 `_check_media_none()` 方法（规则编号顺延为 **R-092**）+ 辅助 `_meta_declares_no_media()`；
- 在 `run()` 中 `_check_v2_features()` 之后挂载 `_check_media_none()`；
- 判定逻辑：当 `runtime.media_hint == "none"`（或 meta 声明「无介质」）时，必须满足 ①`emulator` 显式声明（静态展示为 `"none"`、专用后端为合法模拟器 id，如 manchester-baby 的 `davidpsharp-baby`；缺省/null/空串判缺失）②`bios_required == false` ③`bios_guide_url == null`，任一缺失/冲突 → `FAIL R-092 runtime.json <消息>` 并计入末行 FAIL 计数；对 media_hint 非 none 的包零影响（不产出行）。
- **口径校正（据实测）**：任务书「emulator == none」为 dial-up-modem 先例形态；实测存量 27 个 media:none 包中 manchester-baby 为 `emulator=davidpsharp-baby`（无介质 + 专用后端合法形态），若强制 emulator==none 会把门禁打到 101/102。故断言按「emulator 显式声明（none 或专用后端 id）」落地，既满足「存量 none 包应 PASS」又守住门禁 102/102。
- 未改 schema、未改其他 .py、未新增常驻夹具（反例用临时目录破坏法）。

## 三、验收证据（全日志）
```
① tests/run_tests.py → 结果：PASS 21，FAIL 0（RC=0）
② validate.py content/test-device → 总计 54 条：PASS 54，FAIL 0（RC=0）
③ validate.py D:\work\05\repo\content\dial-up-modem → 总计 81 条：PASS 81，FAIL 0，
   含「PASS R-092 media:none 声明字段完备」（RC=0）
③' validate.py D:\work\03\repo\content\manchester-baby → 总计 129 条：PASS 129，FAIL 0，
   含「PASS R-092」（emulator=davidpsharp-baby 专用后端，RC=0）
④ verify_all --daily --cache → 结果：102/102 通过（RC=0，改后复跑门禁全绿）
⑤ 反例自测（临时目录破坏法）：
   破坏 emulator=null → FAIL R-092 emulator 未声明（RC=1）
   破坏 bios_required=true → FAIL R-092 bios_required=True（应为 false）（RC=1）
   （临时目录落在系统 temp，未留在 02 仓库）
```

## 四、遗留/未做
- 新规则编号 **R-092**，沿用现有 `FAIL R-xxx <path> <消息>` 输出格式与 FAIL 计数。
- 与 342-E / 342-S 依赖：本卡「断言先行」，不依赖 schema 新字段（342-S 评审的 media 声明字段、firmware_refs 字段均未落地）；342-E 评审稿将注明与本断言的一致性（emulator=none + bios_required=false + bios_guide_url=null 三字段）。
- 未触碰 schema、未修改 03/05 线包文件（只读校验 dial-up-modem）；未做任何 git 操作。
