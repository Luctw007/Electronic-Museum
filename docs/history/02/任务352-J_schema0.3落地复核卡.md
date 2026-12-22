# 任务352-J_schema0.3落地复核卡（352-J · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
承接 347-T 遗留第 6 条（schema spec_version 0.3 已落地）：对 347-H 落地的 schema 0.2→0.3 做独立落地复核，确认 title/spec_version 枚举/firmware_refs 字段三处改动正确、validate.py 消费点一致、存量 93 包零回归。只读复核，不改 schema、不改 validate.py。

## 二、前置
- D:\work\02\repo\content\schema\device_spec.schema.json（347-H 落地后应为 title v0.3，现 15701 字节）
- D:\work\02\repo\docs\schema_spec_0.3落地说明.md（347-H 产物，2420 字节）
- D:\work\02\repo\docs\schema新字段评审_342S.md（342-S 结论）
- D:\work\02\repo\tools\validate\validate.py（R-071/R-002 消费点）
- D:\work\02\repo\docs\TASK-347-H_完成报告.md
- D:\work\02\repo\docs\347轮总览.md（遗留第 6 条：schema 0.3 已落地、存量 93 包零回归）

## 三、交付物
D:\work\02\repo\docs\schema0.3落地复核_352J.md（新增，复核说明）：
①schema 现态逐项核对——title 含 v0.3、meta.spec_version enum [0.2,0.3]（0.2 存量包向后兼容）、meta.firmware_refs（可选数组，`[{name, hash, url, license_note}]`，url 须 http/https）、$defs.firmware_ref（additionalProperties:false）；
②validate.py 消费点核对——R-071 spec_version ∈ {0.2,0.3}、R-002 firmware_refs 形态经 schema 自动校验（meta.properties 挂 $ref）；
③media 声明字段「搁置」保持——media:none 语义走 R-092 + runtime.media_hint，不依赖新字段；
④存量 93 包零回归——spec_version enum 保留 "0.2"，93 包全部 spec_version=0.2 仍过闸（verify_all 102/102 实测）；
⑤与 347-H 落地说明的一致性核对——diff 摘要 / 影响面 / 迁移策略与实际现态一致；
⑥结论——schema 0.3 落地完整、零回归、无残留待定。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0；
`python D:\work\02\repo\tools\validate\validate.py D:\work\02\repo\content\test-device` → FAIL 0；
`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 102/102 通过、RC=0（存量 93 包零回归）；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0。
贴四段日志 + schema 现态字段摘录 + 复核结论。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。不改 schema、不改 validate.py；media 声明字段不落地（342-S 已裁决搁置）；不反向破坏存量包校验。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-J_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含 schema 0.3 落地确认关闭遗留第 6 条）。
