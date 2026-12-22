# 任务347-N_CONTRIBUTING修订v3卡（347-N · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 347-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
把 CONTRIBUTING.md 由 v2 修订为 v3：在 v2 四件口径基础上补入 R-092 media:none 口径（347-E 定稿语义），并同步 347-F/H 规范版本（v0.6.4 / schema spec_version 0.3）。只改本文件。

## 二、前置
- D:\work\02\repo\docs\CONTRIBUTING.md（现 v2，18272 字节；§三槽位贡献、§四自测口径、§五红线、§六衔接）
- D:\work\02\repo\docs\TASK-342-L_完成报告.md（v2 修订口径）
- D:\work\02\repo\docs\规范增补_v0.6.4.md（347-F 定稿，若已出）
- D:\work\02\repo\docs\TASK-347-E_完成报告.md（media:none 语义，若已出）
- D:\work\02\repo\docs\内容包与目录规范_v0.6.md、规范v0.5_槽位契约章定稿.md（347-K，若已出）

## 三、交付物
修改 D:\work\02\repo\docs\CONTRIBUTING.md → v3：
①标题改「（v3）」+ 头部追加 v3 变更说明（TASK-347-N，列出修订口径）；
②§四自测口径补 R-092 media:none 口径——media_hint=none（或「无介质」）的包必须 emulator 显式声明（none 或专用后端 id）+ bios_required=false + bios_guide_url=null，引用 347-E 定稿条文；
③规范版本引用更新——贡献门槛四件中的「规范 v0.6.x 体系」补入 v0.6.4（347-F），schema 相关指引若涉及 spec_version 更新为 0.3（347-H，以裁决结果为准）；
④§三槽位贡献引 v0.5 槽位契约定稿（347-K，若已出）替换原草案引用；
⑤§五红线五条保持；§六衔接章节保持指引性——git 收口由统筹负责，本线不做任何 git 操作；文档内不得出现任何 git 操作指令。

## 四、验收证据要求
贴修订前后小节对照（改动小节清单 + diff 摘要）；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0（文档修订不得破坏校验基线）；
核对 CONTRIBUTING.md 全文不含任何 git 操作指令（仅保留「git 收口由统筹负责，本线不做任何 git 操作」表述）。贴证据。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\（仅 CONTRIBUTING.md 一份文件）；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-347-N_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
