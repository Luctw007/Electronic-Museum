# 任务352-H_catalog_ref台账漂移复核卡（352-H · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
滚动复核 catalog_ref 台账漂移：确认 registry 1583 条 = 目录使用 1583 条（未使用 0）、REF-01~04 全 0，追踪自 342-G 以来的反链漂移。只读复核，不改 registry、不改目录 jsonl、不改反链。

## 二、前置
- D:\work\02\repo\docs\catalog_ref复核_342G.md（342-G 产物，上轮漂移复核基线）
- D:\work\02\repo\docs\catalog\registry.jsonl（1583 行，只读）
- D:\work\02\repo\tools\validate\catalog_ref_check.py（REF-01 悬空/REF-02 反链缺失/REF-03 台账漂移/REF-04 形态非法）
- D:\work\02\repo\docs\347轮总览.md（347-T 一致性核对：registry 1583 = 目录 1583、FAIL 0）
- D:\work\01\repo\01\scripts\verify_all.py（只读运行）

## 三、交付物
D:\work\02\repo\docs\catalog_ref台账漂移复核_352H.md（新增，滚动复核说明）：
①REF-01 悬空——目录条目引用了 registry 不存在的 id，要求 0（以 catalog_ref_check 实测为准）；
②REF-02 反链缺失——registry 在册 id 无目录条目反链，要求 0；
③REF-03 台账漂移——registry 条数 vs 目录使用条数 vs 未使用条数，要求 1583 = 1583（未使用 0）；
④REF-04 形态非法——id 形态不合规，要求 0；
⑤漂移追踪——对照 342-G 基线登记本轮是否新增漂移（348~351 轮 0 新包入闸，预计维持 1583 = 1583）；
⑥结论——台账零漂移，registry 与目录条数一致。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01 悬空 0、REF-02 反链缺失 0、REF-03 台账漂移 registry 1583/目录使用 1583（未使用 0）、REF-04 形态非法 0；FAIL 0；
`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 102/102 通过、RC=0；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → FAIL 0。
贴三段日志（含 REF-03 行完整摘录）。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。不改 registry、不改目录 jsonl、不改反链；漂移只登记不代修（修属产包线职责）。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-H_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
