# 任务342-H_taxonomy分类学v0.7草案卡（342-H · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
为通信/手机中分类细化起草 taxonomy v0.7 草案：拨号上网外设、寻呼机、传真机、GSM 手机世代四个候选细化方向。草案不改 taxonomy.json，只产候选变更清单与裁决建议。

## 二、前置
- D:\work\02\repo\docs\taxonomy.json（官方分类树，taxonomy_check.py 唯一权威源）
- D:\work\02\repo\tools\index\taxonomy_check.py（读 taxonomy.json、扫 03/05 目录 taxonomy_path、产出孤路径清单）
- D:\work\01\repo\01\catalog_index\manifest.json（只读，27 片中分类分片现状：通讯与移动__手机/传呼机/PDA/无绳电话/卫星电话/车载电话、办公与计算外设__调制解调器）
- D:\work\02\repo\docs\规范增补_v0.6.1.md（media_class 推定规则章 R20~R27/R42~R48）
- D:\work\02\repo\docs\规范增补_v0.6.3评审稿.md（342-E 产物，通信外设谱系口径联动，若已出）

## 三、交付物
D:\work\02\repo\docs\taxonomy_v0.7草案.md（新增），每项含「现状 / 候选变更 / 影响面 / 裁决建议」：
①拨号上网外设——办公与计算外设__调制解调器（现 5 条）下细化：声学耦合 / 直连 / 56K 等清单级子类，或另立「拨号上网外设」谱系（列候选）；
②寻呼机——taxonomy.json「寻呼机」与目录分片「传呼机」名称口径统一 + 数字寻呼/汉字寻呼细分；
③传真机——现无中分类；建议新增位置（办公与计算外设 或 通讯与移动）列候选与影响（media_class 推定、分片归属）；
④GSM 手机世代——通讯与移动__手机下按 1G 模拟 / 2G GSM / 2.5G / 3G 世代细分，与 342-E 掌机内置固化 ROM 红线口径对齐（固件只清单级引用）。
草案明确标注：不修改 taxonomy.json，候选变更需统筹裁决后另卡落地。

## 四、验收证据要求
跑 `python D:\work\02\repo\tools\index\taxonomy_check.py` 记录当前基线（孤路径数/条目数以实值为准，若孤路径非 0 据实登记为整改输入）；
草案覆盖四项细化主题且每项含候选变更清单与裁决建议；贴 taxonomy.json 相关段落摘录与分片清单佐证。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不改 taxonomy.json、不改 taxonomy_check.py、不改目录 jsonl。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-H_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
