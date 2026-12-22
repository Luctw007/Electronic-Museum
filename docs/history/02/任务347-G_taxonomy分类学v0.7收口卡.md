# 任务347-G_taxonomy分类学v0.7收口卡（347-G · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 347-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
把 342-H 产出的 taxonomy v0.7 草案四项候选细化（拨号上网外设 / 寻呼机 / 传真机 / GSM 手机世代）收口为定稿方案，供统筹裁决后另卡落地 taxonomy.json。只定稿方案文档，不改 taxonomy.json。

## 二、前置
- D:\work\02\repo\docs\taxonomy_v0.7草案.md（342-H 草案）
- D:\work\02\repo\docs\taxonomy.json（官方分类树，taxonomy_check.py 唯一权威源）
- D:\work\02\repo\tools\index\taxonomy_check.py（读 taxonomy.json、扫 03/05 目录 taxonomy_path、产出孤路径清单）
- D:\work\02\repo\docs\TASK-342-H_完成报告.md（关键发现：调制解调器条目 taxonomy_path 错挂「轨迹球」）
- D:\work\02\repo\docs\规范增补_v0.6.1.md（media_class 推定规则 R20~R27/R42~R48）
- D:\work\02\repo\docs\规范增补_v0.6.4.md（347-F 产物，通信外设谱系口径联动，若已出）

## 三、交付物
D:\work\02\repo\docs\taxonomy_v0.7定稿.md（新增，定稿方案），四项逐项给「定稿结论 / 落地清单 / 影响面 / 落地时机」：
①拨号上网外设——定稿：新增中分类 + 修正调制解调器条目错挂「轨迹球」（方案 A 推荐，342-H 已列）；落地清单列待改 taxonomy_path 条目；
②寻呼机——定稿：名称统一为「寻呼机」（taxonomy.json 权威名）、「传呼机」为别名，数字/汉字寻呼细分列候选落地顺序；
③传真机——定稿：新增中分类，归属「通讯与移动」+ 走谱系清单级（342-F 口径）；
④GSM 手机世代——定稿：手机 171 条按 1G/2G/2.5G/3G 世代细分，分步落地顺序；
⑤明确定稿：不改 taxonomy.json，候选变更需统筹裁决后另卡落地；落地时同步 media_class 推定规则与目录分片归属。

## 四、验收证据要求
跑 `python D:\work\02\repo\tools\index\taxonomy_check.py` 记录当前基线（孤路径数/条目数以实值为准，若孤路径非 0 据实登记）；
定稿覆盖四项细化主题且每项含定稿结论与落地清单；贴 taxonomy.json 相关段落摘录佐证。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不改 taxonomy.json、不改 taxonomy_check.py、不改目录 jsonl。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-347-G_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含落地另卡移交）。
