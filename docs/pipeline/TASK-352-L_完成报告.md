# TASK-352-L 完成报告

## 一、任务
把 CONTRIBUTING.md 由 v3 修订为 v4：补入 taxonomy v0.7 已落地口径（352-E）与 firmware_refs 字段已采纳指引（352-F），并同步 schema spec_version 0.3 落地。只改本文件。

## 二、交付物
修改 `D:\work\02\repo\docs\CONTRIBUTING.md` → v4（19565 → 20916 字节）：
① 标题改「（v4）」+ 头部追加 v4 变更说明（TASK-352-L，四条修订口径）；
② §四自测口径补 firmware_refs 字段指引（meta 层 firmware_refs 可选数组，清单级引用、不进仓不下载，引 v0.6.4-03）；
③ §四分类指引补 taxonomy v0.7 已落地口径（新增调制解调器/传真机/手机世代子类，以 taxonomy.json 权威树为准）；
④ 规范版本引用更新（schema spec_version 0.3 已落地，枚举 [0.2,0.3]）；
⑤ §五红线五条保持、§六衔接指引性保持。

## 三、验收证据
```
① 修订前后小节对照：§四（补 firmware_refs + taxonomy 口径）、头部 v3→v4、版本引用更新。
② tests/run_tests.py → PASS 21，FAIL 0
③ catalog_ref_check → REF-01~04 全 0、FAIL 0
④ 全文 grep git add/commit/push/clone/checkout/tag/status：0 命中（仅保留「git 收口由统筹负责」表述）
```

## 四、遗留/未做
- 只改 CONTRIBUTING.md 一份文件；§五红线五条、§六指引性保持未动。
- 未做任何 git 操作。
