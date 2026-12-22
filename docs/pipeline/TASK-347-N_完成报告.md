# TASK-347-N 完成报告

## 一、任务
把 CONTRIBUTING.md 由 v2 修订为 v3：在 v2 四件口径基础上补入 R-092 media:none 口径，并同步 347-F/H 规范版本（v0.6.4 / schema spec_version 0.3）。只改本文件。

## 二、交付物
修改 `D:\work\02\repo\docs\CONTRIBUTING.md` → v3（18272 → 19565 字节）：
① 标题改「（v3）」+ 头部追加 v3 变更说明（TASK-347-N，四条修订口径）；
② §四自测口径补 R-092 media:none 口径（emulator 显式声明 + bios_required=false + bios_guide_url=null，引 347-E 定稿条文 + v0.6.4-01）；
③ 规范版本引用更新（贡献门槛四件「规范 v0.6.x 体系」补 v0.6.4；schema spec_version 更新为 0.3）；
④ §三槽位贡献引 v0.5 槽位契约定稿（347-K）替换原草案引用；
⑤ §五红线五条保持、§六衔接指引性保持。

## 三、验收证据
```
① 修订前后小节对照：§四（补 R-092 口径 + 门槛四件补 v0.6.4）、§三（引契约定稿）、§〇/§七附录（版本引用更新）、标题 v2→v3。
② tests/run_tests.py → PASS 21，FAIL 0（文档修订未破坏校验基线）。
③ 全文 grep git add/commit/push/clone/checkout/tag/status：0 命中（仅保留「git 收口由统筹负责」表述）。
```

## 四、遗留/未做
- 只改 CONTRIBUTING.md 一份文件；§五红线五条、§六指引性保持未动。
- 未做任何 git 操作。
