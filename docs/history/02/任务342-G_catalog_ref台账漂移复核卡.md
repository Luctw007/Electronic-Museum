# 任务342-G_catalog_ref台账漂移复核卡（342-G · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
复跑 catalog_ref_check，确认 REF-02 反链缺失 0 / REF-03 台账漂移 0（registry 1583 = 目录 1583）/ REF-04 形态非法 0，产出本轮复核说明并贴日志尾部。

## 二、前置
- D:\work\02\repo\tools\validate\catalog_ref_check.py（REF-01 悬空引用 / REF-02 反链缺失 / REF-03 台账漂移 / REF-04 形态非法，只报告不改文件）
- D:\work\02\repo\docs\catalog\registry.jsonl（1583 行，只读）
- D:\work\02\repo\docs\catalog_ref十巡归档_v1.md（337-K 上巡基线）
- D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl、D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl（只读）
- D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl、D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl、D:\work\05\repo\docs\catalog\电子宠物类_目录增补_v1.jsonl（只读）

## 三、交付物
D:\work\02\repo\docs\catalog_ref复核_342G.md（新增）：
①复跑结果四行——REF-01 悬空包引用 0、REF-02 反链缺失 0、REF-03 台账漂移 0（registry 1583 条 / 目录使用 1583 条 / 未使用 0）、REF-04 关联包形态非法 0，末行 FAIL 0；
②逐类口径说明（四类判定的语义与样例行，如出现非 0 据实登记并给出修复去向）；
③与 337-K 十巡基线对比（无漂移或有新增差异）；
④复核说明（内容包 93 个 / 目录条目 1583 行，以实测为准）。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0、退出码 0，贴日志**尾部**（含 FAIL 计数行）与退出码；
`python D:\work\02\repo\tools\index\id_registry.py --report` → 交叉核对 registry 行数 1583（贴输出）。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。只读复跑，不修目录、不改 registry、不改他线文件；若出现非 0 项只登记与给修复去向，不代修。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-G_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
