# 任务352-G_validate全量回归复核卡（352-G · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
在 347-E media:none 语义定稿、352-E taxonomy 工具链落地、352-F firmware_refs 收尾后，对 validate 全量回归：确认 93 内容包全部全绿（R-092 media:none 两类合法形态 PASS + 非 none 包零影响），门禁 102/102 保持。只读回归复核，不改 validate.py 判定逻辑。

## 二、前置
- D:\work\02\repo\tools\validate\validate.py（R-092 `_check_media_none()`，342-F 落地、347-E 确认文案）
- D:\work\02\repo\docs\validate_R-092回归_347L.md（347-L 产物，上轮回归结论）
- D:\work\02\repo\docs\TASK-342-F_完成报告.md、TASK-347-E_完成报告.md
- D:\work\02\repo\docs\规范增补_v0.6.4.md（347-F 定稿）
- D:\work\02\repo\tools\validate\tests\run_tests.py
- D:\work\02\repo\content\test-device（夹具基线）

## 三、交付物
D:\work\02\repo\docs\validate全量回归_352G.md（新增，回归复核说明）：
①media:none 包全量清单——以 verify_all/目录扫 `media_hint=none` 实测为准，逐包登记判定形态（静态 none / 专用后端 / 其它）与 R-092 结论（PASS）；
②两类合法形态回归——dial-up-modem（emulator=none 静态）+ manchester-baby（emulator=davidpsharp-baby 专用后端）各 PASS；
③非 none 包零影响回归——抽验若干非 none 包确认不产 R-092 行、FAIL 0；
④全量门禁回归——93 内容包 + 9 非包步 = 102 步全绿（verify_all --daily --cache 实测）；
⑤反例自测（临时目录破坏法）——破坏 emulator=null / bios_required=true 后重跑确认 R-092 命中 FAIL（临时目录勿留在 02 仓库）；
⑥结论——validate 全量回归全绿，与 347-E 定稿条文一致。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0；
`python D:\work\02\repo\tools\validate\validate.py D:\work\02\repo\content\test-device` → FAIL 0；
`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 102/102 通过、RC=0；
`python D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\dial-up-modem` 与 `D:\work\03\repo\content\manchester-baby` → 各 FAIL 0 且 R-092 PASS；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0。
贴全部日志与退出码 + 反例自测结论。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。不改 validate.py 判定逻辑、不改 schema、不修改 03/05 线包文件（只读校验）。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-G_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
