# 任务352-F_firmware_refs字段收尾复核卡（352-F · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
承接 347-T 遗留第 3 条（342-S firmware_refs「待定」已裁决为「采纳」）：对 347-H 已落地的 firmware_refs 字段做收尾复核，确认 schema spec_version 0.3 与 validate.py 消费点已一致落地、media 声明字段维持「搁置」。只读复核，不改 schema、不改 validate.py 判定逻辑。

## 二、前置
- D:\work\02\repo\content\schema\device_spec.schema.json（347-H 落地后应为 title v0.3、meta.spec_version enum [0.2,0.3]、新增 meta.firmware_refs + $defs.firmware_ref）
- D:\work\02\repo\docs\schema_spec_0.3落地说明.md（347-H 产物，diff 摘要 + 影响面 + 迁移策略）
- D:\work\02\repo\docs\schema新字段评审_342S.md（342-S 结论：media 字段搁置、firmware_refs 采纳待定）
- D:\work\02\repo\tools\validate\validate.py（R-071 spec_version ∈ {0.2,0.3}、R-002 firmware_refs 形态经 schema 自动校验）
- D:\work\02\repo\docs\TASK-347-H_完成报告.md

## 三、交付物
D:\work\02\repo\docs\firmware_refs收尾复核_352F.md（新增，复核说明）：
①「已采纳」落地事实核对——schema 现态逐项核对：title 含 v0.3、meta.spec_version 枚举 [0.2,0.3]、meta.firmware_refs（可选数组，`[{name, hash, url, license_note}]`，name 必填、url 须 http/https）、$defs.firmware_ref（additionalProperties:false）；
②validate.py 消费点核对——R-071 由 `== "0.2"` 改为 `in ("0.2","0.3")`；firmware_refs 形态由 R-002 全量 schema 校验自动覆盖（meta.properties 挂 $ref），无独立新断言编号；
③media 声明字段「搁置」保持——media:none 语义仍走 R-092 + runtime.media_hint，不依赖新字段；
④存量 93 包兼容复核——spec_version enum 保留 "0.2"，93 包全部 spec_version=0.2 仍过闸（verify_all 102/102 实测）；
⑤收尾结论——firmware_refs「已采纳」落地完整、无残留待定项，与 347-F v0.6.4-03 掌机固化 ROM 红线对齐（清单级引用、不进仓不下载）。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0；
`python D:\work\02\repo\tools\validate\validate.py D:\work\02\repo\content\test-device` → FAIL 0；
`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 102/102 通过、RC=0（存量 93 包零回归）；
贴三段日志 + schema 现态字段摘录 + 复核结论。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。不改 schema、不改 validate.py 判定逻辑；media 声明字段不落地（342-S 已裁决搁置）；不反向破坏存量包校验。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-F_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含 media 声明字段搁置状态、firmware_refs 待定项关闭结论）。
