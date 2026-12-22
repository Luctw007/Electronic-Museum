# 任务352-C_ROADMAP里程碑盘点v11（352-C · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
接 347-C 的盘点 v10，滚动复核 1.0 三判据达成度并另存 v11。达成度以实值为准，不改变三项完成判据与任务量估算。

## 二、前置
- D:\work\02\repo\docs\ROADMAP里程碑盘点_v10.md（347-C 产物，1944 字节）
- D:\work\02\repo\docs\ROADMAP.md（352-B 滚动后应为 v2.9，只读核对）
- D:\work\01\repo\01\scripts\verify_all.py（只读运行）
- D:\work\02\repo\tools\validate\catalog_ref_check.py

## 三、交付物
D:\work\02\repo\docs\ROADMAP里程碑盘点_v11.md（新增，另存不改 v10）：
①1.0 三判据达成度滚动——内容包数（v10 基线 93 包/102 步 → 本轮以 verify_all 实测为准，348~351 轮 0 新包入闸预计维持 93 包/102 步）；四厅台本文本齐（第三批草案 10/10 + 第四批全量已出，tour 落地待定）；槽位 ≥5 真跑（仍为最大缺口，F-13 未落地、B-4 实测权威值未出）；
②剩余里程碑清单——第三批用户点头（执行链维持待触发）、第四批 BlackBerry 850 补录（已 343-B 裁决案 A，待 01 线登记）、B-4 实测回写、F-13 槽位 ≥5 真跑、A-4 机械设备开题、C-3 sign_ref 落地；
③偏差登记（vs v10）——内容包 93→93（348~351 轮 0 新包）、门禁 102→102、非包步 9 保持不变（以实测为准）；
④结论——三项完成判据不改变。

## 四、验收证据要求
`python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 102/102 通过、RC=0（以实测为准）；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → FAIL 0。
贴三段日志。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。达成度以实值为准；不改变三项完成判据与任务量估算；v10 文件不改。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-C_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
