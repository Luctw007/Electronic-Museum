# 任务347-H_schema_spec_version_0.3落地卡（347-H · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 347-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
把 342-S 评审结论落地为 schema spec_version 0.2→0.3：采纳 firmware_refs 字段（待定项先按统筹裁决结果落地），同步校验器消费点与迁移策略。只改 schema + validate.py（若统筹已裁决采纳），不改包文件。

## 二、前置
- D:\work\02\repo\content\schema\device_spec.schema.json（母本，title v0.2，draft 2020-12；runtime.media_hint 枚举 none/cartridge/disk/firmware/tape/cd_rom/floppy；meta/runtime 均 additionalProperties:false）
- D:\work\02\repo\docs\schema新字段评审_342S.md（342-S 结论：①media 声明字段建议搁置、②firmware_refs 建议采纳（待定））
- D:\work\02\repo\tools\validate\validate.py（schema 校验消费方）
- D:\work\02\repo\docs\规范增补_v0.6.4.md（347-F 产物，掌机固化 ROM 红线口径联动，若已出）
- D:\work\02\repo\docs\TASK-342-S_完成报告.md

## 三、交付物
1. D:\work\02\repo\content\schema\device_spec.schema.json → spec_version 0.2→0.3（title 改 v0.3）：新增 firmware_refs 字段（`[{name, hash, url, license_note}]`，可选、清单级引用、不进仓不下载）；media 声明字段按 342-S 裁决**搁置不落地**（media:none 语义走 R-092，不依赖新字段）；
2. D:\work\02\repo\tools\validate\validate.py（仅限本文件）：同步 spec_version 校验消费点（若 validator 校验 spec_version 值或 firmware_refs 形态），不改 R-092 判定逻辑；
3. D:\work\02\repo\docs\schema_spec_0.3落地说明.md（新增）：影响面评估（additionalProperties:false 拦截点、存量 93 包零改动兼容、validate.py 校验点清单、firmware_refs 与 BIOS/ROM 红线对齐）。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0；
`python D:\work\02\repo\tools\validate\validate.py D:\work\02\repo\content\test-device` → FAIL 0；
`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 102/102 通过、RC=0（存量 93 包零回归）；
贴三段日志 + schema 改动 diff 摘要 + 影响面说明。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。media 声明字段不落地（342-S 已裁决搁置）；若 firmware_refs「待定」未获统筹采纳，本卡仅出迁移说明、不改 schema；不反向破坏存量包校验。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-347-H_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含 firmware_refs 待定项裁决状态）。
