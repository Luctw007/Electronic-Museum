# 任务342-K_第四批allocate预研卡（342-K · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
为第四批 9 台真号在册设备 + BlackBerry 850 起草规范侧前置清单（目录位 / device_id / 反链 / 许可），并预研 allocate 结论。预研不 allocate、不改 jsonl、不产包。

## 二、前置
- D:\work\02\repo\docs\第四批目录id在册复核卡_v5.md（337-D，9 台真号逐条表）
- D:\work\02\repo\docs\第四批产包验收清单_v7.md（337-E，口径卡 9/10 + 分档硬底线）
- D:\work\02\repo\docs\许可台账_v1.md（只读）
- D:\work\02\repo\tools\index\id_registry.py（--report 只读核对）
- D:\work\02\repo\tools\validate\catalog_ref_check.py

## 三、交付物
D:\work\02\repo\docs\第四批allocate预研_342K.md（新增）：
①目录位表——9 台 planned 真号在册：Amstrad CPC 464（C-PC-000059）、Atari 800（C-PC-000027）、Nokia 5110（M-MP-000016）、Motorola StarTAC（M-MP-000027）、Manchester Mark 1（C-EC-000011）、IBM 701（C-MF-000001）、Osborne 1（C-PC-000115）、TI-99/4A（C-PC-000063）、Palm III（M-PD-000005）；BlackBerry 850（M-MP-000172）目录条目缺失，补录裁决在 03 线；
②device_id 清单——amstrad-cpc-464 / atari-800 / nokia-5110 / motorola-startac / manchester-mark-1 / ibm-701 / osborne-1 / ti-99-4a / palm-iii + blackberry-850（预占，待补录后启用）；
③allocate 结论——第四批无需 allocate：9 台真号在册，点头后产包直接回填 device_id + status=done；
④反链义务——产包过闸后按 REF-02 回填目录反链（规范增补_v0.6.2 §六）；
⑤许可口径——第四批 emulator 全 none，THIRD_PARTY 三件套 + BIOS/ROM 红线（只清单级引用、不进仓不下载）；
⑥BlackBerry 850 补录后第四批 10/10 收官路径。

## 四、验收证据要求
`python D:\work\02\repo\tools\index\id_registry.py --report` → 确认 9 个目录 id 均在 registry（贴对应输出）；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0。
贴两段日志。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不 allocate、不改 registry、不改 jsonl、不代 03 线补录；目录 id 以实值为准。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-K_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
