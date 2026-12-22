# 任务342-I_id_registry一致性复核卡（342-I · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
复核 id_registry 台账与目录 1583 条的一致性：先 --help 确认命令面，再 --report 看各大类码统计，最后 verify 目录文件要求重复/越界/格式错 0。只读复核，不 allocate、不改 registry。

## 二、前置
- D:\work\02\repo\tools\index\id_registry.py（allocate/rebuild/verify/--report 四操作，registry 默认路径 D:\work\02\repo\docs\catalog\registry.jsonl）
- D:\work\02\repo\docs\catalog\registry.jsonl（1583 行，只读）
- D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl、D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl（只读）
- D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl、D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl、D:\work\05\repo\docs\catalog\电子宠物类_目录增补_v1.jsonl（只读）
- D:\work\02\repo\docs\id_registry_月度审计_2027-05.md（337-L 上期基线）

## 三、交付物
D:\work\02\repo\docs\id_registry复核_342I.md（新增）：
①--help 输出摘录（命令面确认，贴输出头部）；
②--report 各大类码使用统计（registry 1583 行 + 目录扫描，逐大类数字）；
③verify 五个目录文件结果——重复 0 / 越界 0 / 格式错 0（逐文件判定）；
④一致性结论——registry 1583 条 = 目录 1583 条、未使用 0；与 337-L 月度审计基线对比（无漂移或据实登记）。

## 四、验收证据要求
按序执行并贴日志：
`python D:\work\02\repo\tools\index\id_registry.py --help`（贴输出头部）；
`python D:\work\02\repo\tools\index\id_registry.py --report`；
`python D:\work\02\repo\tools\index\id_registry.py verify D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl D:\work\03\repo\docs\catalog\通讯与移动大类_目录_v3.jsonl D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl D:\work\05\repo\docs\catalog\电子宠物类_目录增补_v1.jsonl` → 全部 0。
贴三段日志与退出码。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。只读复核：不 allocate、不 rebuild、不改 registry.jsonl、不改目录 jsonl。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-I_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
