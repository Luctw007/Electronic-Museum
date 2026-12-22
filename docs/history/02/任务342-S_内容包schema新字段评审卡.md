# 任务342-S_内容包schema新字段评审卡（342-S · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
对 device_spec.schema.json 候选新字段（media 声明、固件清单级字段）做评审，产出评审稿供统筹裁决。只评审不改 schema。

## 二、前置
- D:\work\02\repo\content\schema\device_spec.schema.json（母本，draft 2020-12，title v0.2；runtime.media_hint 枚举 none/cartridge/disk/firmware/tape/cd_rom/floppy；meta/runtime 均 additionalProperties:false）
- D:\work\02\repo\tools\validate\validate.py（schema 校验消费方）
- D:\work\05\repo\content\dial-up-modem\runtime.json（只读先例）
- D:\work\02\repo\docs\规范增补_v0.6.1.md（media_class 枚举与「无」悬案）
- D:\work\02\repo\docs\第四批产包验收清单_v7.md、D:\work\02\repo\docs\TASK-342-F_完成报告.md（342-F 断言结论，若已出）

## 三、交付物
D:\work\02\repo\docs\schema新字段评审_342S.md（评审稿，**不改 schema**），候选字段逐条评审（字段名 / 位置 / 类型 / 枚举 / 理由 / 风险 / 裁决建议）：
①media 声明字段——meta 层可选 media 声明（或扩展 runtime.media_hint 枚举）：对齐 342-E「无介质声明」形态（dial-up-modem 先例 media_hint=none），评审与 342-F 断言的关系（断言先行、不依赖 schema 新字段）；
②固件清单级字段——掌机/通讯设备 firmware 清单级引用（候选 firmware_refs: [{name, hash, url, license_note}]），对齐 BIOS/ROM 红线「只清单级引用、不进仓不下载」口径；
③影响面评估表——additionalProperties:false 对新字段的拦截 → 版本迁移策略（spec_version 0.2→0.3 候选）；存量 93 包零改动兼容方案；taxonomy/目录 media_class 字段联动；validate.py 校验点清单。
每个候选字段给「建议采纳 / 建议搁置 / 待定」结论与理由。

## 四、验收证据要求
评审稿含影响面评估表（validate.py 消费点、旧包兼容、迁移策略）；
`python D:\work\02\repo\tools\validate\validate.py D:\work\02\repo\content\test-device` → FAIL 0（证明未改 schema、基线未破坏）；
贴 schema 相关字段原文摘录（media_hint/bios_required/bios_guide_url 定义行）。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不改 device_spec.schema.json、不改 validate.py；评审结论不得自动生效。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-S_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
