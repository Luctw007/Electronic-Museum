# 任务352-E_taxonomy分类学v0.7工具链落地卡（352-E · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
承接 347-T「taxonomy 落地另卡」遗留：把 347-G 定稿方案的四项候选变更经统筹裁决后正式落地到 taxonomy.json 工具链，并同步 taxonomy_check.py 消费点与 media_class 推定口径。只改 02 侧 taxonomy 工具链，不改 01 线 catalog_index、不改目录 jsonl。

## 二、前置
- D:\work\02\repo\docs\taxonomy_v0.7定稿.md（347-G 定稿方案，四项细化收口 + 落地清单）
- D:\work\02\repo\docs\taxonomy.json（官方分类树，taxonomy_check.py 唯一权威源，现 1726 字节）
- D:\work\02\repo\tools\index\taxonomy_check.py（读 taxonomy.json、扫 03/05 目录 taxonomy_path、产出孤路径清单）
- D:\work\02\repo\docs\TASK-347-G_完成报告.md（定稿方案基线：1583 条、孤路径 0）
- D:\work\02\repo\docs\规范增补_v0.6.1.md（media_class 推定规则 R20~R27/R42~R48）
- D:\work\02\repo\docs\347轮总览.md（遗留第 4 条：taxonomy v0.7 定稿落地另卡）

## 三、交付物
1. D:\work\02\repo\docs\taxonomy.json（改，工具链落地）：按 347-G 定稿落地四项——①办公与计算外设新增「调制解调器」中分类（声学耦合/直连/56K 拨号/ADSL/电缆 子分类）；②通讯与移动新增「传真机」中分类；③通讯与移动__手机下新增世代子类（1G 模拟/2G GSM/2.5G GPRS/3G UMTS，功能机/智能手机保留）；④寻呼机名称以 taxonomy.json 权威名「寻呼机」为准（别名「传呼机」另注，分片名 01 线重建时改）。
2. D:\work\02\repo\tools\index\taxonomy_check.py（仅限本文件，如消费点需同步中分类名才改）：确认校验器与新增中分类/子类兼容，不改判定逻辑、不改输出形态。
3. D:\work\02\repo\docs\taxonomy_v0.7落地说明.md（新增）：逐项登记落地 diff（taxonomy.json 新增节点清单）、media_class 推定规则同步点（调制解调器→none）、目录分片归属交接（新建「调制解调器」分片归 01 线重建）、寻呼机分片名改「寻呼机」随 01 线重建落地、GSM 世代 171 条回填另卡分步执行。

## 四、验收证据要求
`python D:\work\02\repo\tools\index\taxonomy_check.py` → 1583 条目录落在官方树内 1583 条、孤路径 0 条（大分类 0/中分类 0/子分类 0），落地后不引入新孤路径；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → FAIL 0；
贴 taxonomy.json 落地 diff 摘要 + 孤路径结论 + 落地说明路径。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。不改目录 jsonl、不改 01 线 catalog_index；四项变更以 347-G 定稿为事实基准，不擅自增删候选；GSM 171 条条目 taxonomy_path 回填不本卡执行（另卡分步落地）。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-E_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含 GSM 171 条回填另卡 + 分片归属 01 线重建交接）。
