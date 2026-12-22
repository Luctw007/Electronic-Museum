# 任务355-P_THIRD_PARTY红线逐包复核卡v3（355-P · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 355-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
产 THIRD_PARTY 红线逐包复核卡 v3（承接 350-R v2）：对 05 侧全部 60 个设备包（含 apple-ii/apple-iie 转正）复核 THIRD_PARTY 三件套齐备性，并抽查 355 轮新候选红线口径命中；**只复核不改包、不改 jsonl**。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\docs\350R_THIRD_PARTY复核.md`（v2 母本，60 包三件套结论）
2. `D:\work\05\repo\docs\done台账滚动_350Q.md`（60 包 device_id 基线）
3. `D:\work\05\repo\docs\research\emu-eco\游戏机线BIOS_ROM红线口径汇总_v4.md`（红线口径，v5 若已落盘则读 v5）
4. `D:\work\05\repo\docs\research\console-batch1\68_355批次候选定案卡.md`（355-D 定案台，若已落盘）

## 三、交付物
`D:\work\05\repo\docs\355P_THIRD_PARTY复核.md`（1500-2500 字节）：
1. 复核命令（只读 PowerShell）+ 实测汇总：`TOTAL_PACKAGES=60`、`TP_MISSING`/`ENC_MISSING`/`ANN_MISSING` 均为空、`ALL_THREE_OK_COUNT=60`。
2. 逐包三件套结论：60/60 齐备、0 缺件（游戏机 46 + 家电外设 12 + 转正 2）。
3. 红线口径抽查命中：沿用 v2 既有命中，新增 355-B/C 两台 + 355-D 定案台（内置固化 ROM 只标注不随附 / 用户自备）。

## 四、验收证据要求
纯文档卡：贴字节数 + 实测汇总块 + 三件套结论 + 抽查命中表。

## 五、积分上限
本轮合计 ≤230；本卡预算 13 积分（逐包复核档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不产包。

## 七、完成报告
`D:\work\05\repo\docs\TASK-355-P_完成报告.md`（500-600 字；贴字节数与实测汇总证据；「遗留/未做」段写：只复核不改包，60 包三件套结论维持 0 缺件）。
