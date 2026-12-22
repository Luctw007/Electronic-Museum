# 任务352-L_CONTRIBUTING修订v4卡（352-L · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
把 CONTRIBUTING.md 由 v3 修订为 v4：在 v3 四件口径 + R-092 media:none 基础上，补入 taxonomy v0.7 已落地口径（352-E）与 firmware_refs 字段已采纳指引（352-F），并同步 schema spec_version 0.3 落地（352-J）。只改本文件。

## 二、前置
- D:\work\02\repo\docs\CONTRIBUTING.md（现 v3，19565 字节；§三槽位贡献、§四自测口径、§五红线、§六衔接）
- D:\work\02\repo\docs\TASK-347-N_完成报告.md（v3 修订口径）
- D:\work\02\repo\docs\taxonomy_v0.7落地说明.md（352-E 产物，若已出）
- D:\work\02\repo\docs\firmware_refs收尾复核_352F.md（352-F 产物，若已出）
- D:\work\02\repo\docs\内容包与目录规范_v0.6.md、规范v0.5_槽位契约章定稿.md（347-K）
- D:\work\02\repo\docs\schema_spec_0.3落地说明.md（347-H）

## 三、交付物
修改 D:\work\02\repo\docs\CONTRIBUTING.md → v4：
①标题改「（v4）」+ 头部追加 v4 变更说明（TASK-352-L，列出修订口径）；
②§四自测口径补 firmware_refs 字段指引——新包如需声明内置固化固件清单，在 meta 层加 `firmware_refs` 数组（可选，`[{name, hash, url, license_note}]`，name 必填、url 须 http/https），清单级引用、不进仓不下载，引 347-F v0.6.4-03 红线；
③§四/分类相关指引补 taxonomy v0.7 已落地口径——分类树已新增「调制解调器」（拨号上网）/「传真机」/手机世代子类（1G/2G/2.5G/3G），选 taxonomy_path 一律以 taxonomy.json 权威树为准（352-E 落地）；
④规范版本引用更新——schema 指引 spec_version 0.3 已落地（枚举 [0.2,0.3]，新包可声明 0.3，存量 0.2 兼容）；
⑤§五红线五条保持；§六衔接章节保持指引性——git 收口由统筹负责，本线不做任何 git 操作；文档内不得出现任何 git 操作指令。

## 四、验收证据要求
贴修订前后小节对照（改动小节清单 + diff 摘要）；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0（文档修订不得破坏校验基线）；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0；
核对 CONTRIBUTING.md 全文不含任何 git 操作指令（仅保留「git 收口由统筹负责，本线不做任何 git 操作」表述）。贴证据。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\（仅 CONTRIBUTING.md 一份文件）；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-L_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
