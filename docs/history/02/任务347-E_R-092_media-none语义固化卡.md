# 任务347-E_R-092_media-none语义固化卡（347-E · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 347-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
把 R-092「media:none 无介质声明」的语义定稿写进规范正文（增补体系）并同步校验器口径，落实 343-T「六、遗留」建议第一条。只定稿语义、固化既有实现，不新引入 schema 字段、不改断言编号。

## 二、前置
- D:\work\02\repo\tools\validate\validate.py（342-F 已实现 `_check_media_none()`，规则编号 R-092）
- D:\work\02\repo\docs\TASK-342-F_完成报告.md（R-092 落地口径：emulator 显式声明 none 或专用后端 id + bios_required=false + bios_guide_url=null）
- D:\work\02\repo\docs\规范增补_v0.6.3评审稿.md（342-E 候选①「无介质声明」形态，编号待裁决）
- D:\work\02\repo\docs\schema新字段评审_342S.md（342-S 结论① media 声明字段建议搁置）
- D:\work\03\repo\docs\TASK-343-T_完成报告.md（R-092 语义裁决列为 344 第一条）
- D:\work\05\repo\content\dial-up-modem\runtime.json、D:\work\03\repo\content\manchester-baby\runtime.json（只读先例：none 与专用后端两种合法形态）

## 三、交付物
1. D:\work\02\repo\docs\规范增补_v0.6.3定稿.md（或统筹裁定的编号，见 347-F，本卡写语义条文）——把 media:none 语义定稿为一条正式增补条文：
①media:none 定义：`runtime.media_hint == "none"`（或 meta 声明「无介质」）的包必须显式声明 `emulator`（静态展示为 `"none"`，专用后端为合法模拟器 id，如 manchester-baby 的 `davidpsharp-baby`）+ `bios_required == false` + `bios_guide_url == null`；缺省/null/空串判缺失；
②三种合法形态——静态 none 包（dial-up-modem 先例）、无介质+专用后端包（manchester-baby 先例）、非 none 包（零影响）；
③与 R-092 断言的对应关系（断言即本条的机器校验），不依赖 schema 新字段（342-S 已裁决 media 声明字段搁置）。
2. D:\work\02\repo\tools\validate\validate.py（若语义条文需微调注释/输出文案才改，仅限本文件）：确认 R-092 输出文案与定稿条文一致，不改规则编号、不改判定逻辑。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0；
`python D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\dial-up-modem` → FAIL 0 且 R-092 PASS；
`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\manchester-baby` → FAIL 0 且 R-092 PASS（专用后端合法形态）；
贴三段日志；正文条文与 R-092 输出文案一致性比对结论。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不改 schema、不新增断言编号、不引入新字段；语义定稿以 342-F 既有实现为事实基准，不得反向改动判定逻辑。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-347-E_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含与 347-F 编号收口、347-L 回归的衔接）。
