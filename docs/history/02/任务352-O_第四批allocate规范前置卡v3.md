# 任务352-O_第四批allocate规范前置卡v3（352-O · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
接 347-Q 滚动 v3：在 BlackBerry 850 经 343-B 裁决为案 A 后，更新第四批 allocate 规范前置清单（9 台真号在册 + 850 定案入册）。预研不 allocate、不改 jsonl、不产包、不代 01/03 线登记。

## 二、前置
- D:\work\02\repo\docs\第四批allocate前置_347Q.md（347-Q 产物，3128 字节）
- D:\work\02\repo\docs\TASK-347-Q_完成报告.md
- D:\work\03\repo\docs\research\BlackBerry850补录裁决_343B.md（只读：案 A 定案入册 M-MP-000172，device_id=blackberry-850）
- D:\work\02\repo\docs\第四批目录id在册复核卡_v5.md（337-D，9 台真号逐条表）
- D:\work\02\repo\docs\第四批产包验收清单_v7.md（337-E）
- D:\work\02\repo\tools\index\id_registry.py（--report 只读核对）、D:\work\02\repo\tools\validate\catalog_ref_check.py

## 三、交付物
D:\work\02\repo\docs\第四批allocate前置_352O.md（新增，滚动 v3）：
①目录位表滚动——9 台 planned 真号在册（Amstrad CPC 464 C-PC-000059 / Atari 800 C-PC-000027 / Nokia 5110 M-MP-000016 / Motorola StarTAC M-MP-000027 / Manchester Mark 1 C-EC-000011 / IBM 701 C-MF-000001 / Osborne 1 C-PC-000115 / TI-99/4A C-PC-000063 / Palm III M-PD-000005）+ BlackBerry 850（M-MP-000172）已 343-B 裁决案 A 定案入册，仍待 01 线登记 + 03 线补录目录条目；
②device_id 清单——9 台 kebab-case + blackberry-850（预占，待补录后启用）；
③allocate 结论——第四批无需 allocate：9 台真号在册、850 定案入册，点头后产包直接回填 device_id + status=done；
④反链义务（REF-02）；⑤许可口径（emulator 全 none + THIRD_PARTY 三件套 + BIOS/ROM 红线；850 固件受版权保护、不下载不随附、用户自备）；⑥850 补录后第四批 10/10 收官路径（三步：统筹点头 → 01 线登记 → 03 线补录回填）。

## 四、验收证据要求
`python D:\work\02\repo\tools\index\id_registry.py --report` → 确认 9 个目录 id 均在 registry（贴对应输出），并核实 M-MP-000172 当前仍未入 registry（待补录，据实登记）；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → FAIL 0。
贴三段日志。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。不 allocate、不改 registry、不改 jsonl、不代 01/03 线登记补录；850 裁决结论照录、不擅自改案。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-O_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
