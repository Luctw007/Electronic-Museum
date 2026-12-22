# 任务350-H_console-batch2序列总索引v6（350-H · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 350-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
把 console-batch2 序列总索引滚动至 v6：沿用 v5（345-E 产出，42 号），补登记 350 轮新卡（S279/S280、掌机谱系续_350M），复核 done 数不变（G-HH 11 台）。只增不改，另存 v6 不改 v5。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\docs\research\console-batch2\42_console-batch2序列总索引_v5.md`（母本）
2. `D:\work\05\repo\docs\research\console-batch2\S279_MacintoshII研究卡.md`（350-D 产出）
3. `D:\work\05\repo\docs\research\console-batch2\S280_中华学习机短卡.md`（350-E 产出）
4. `D:\work\05\repo\docs\research\console-batch2\掌机谱系续_350M.md`（350-M 产出）
5. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-HH done 实测）

## 三、交付物
`D:\work\05\repo\docs\research\console-batch2\43_console-batch2序列总索引_v6.md`（>1500 字节）：
1. v5 全量沿用（00-42 号全部登记）；
2. 新增登记 350 轮三卡：S279_MacintoshII研究卡、S280_中华学习机短卡、掌机谱系续_350M；
3. done 实测滚动复核：G-HH 11 台不变（逐台 device_id：game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita）；
4. v5→v6 变更说明；另存 v6 不改 v5。

## 四、验收证据要求
贴交付物字节数（>1500）+ 三卡登记行 + G-HH 11 台复核行。命令示例（只读）：
`Get-Item "D:\work\05\repo\docs\research\console-batch2\43_console-batch2序列总索引_v6.md" | Select-Object Name,Length`

## 五、积分上限
本轮 350-A~T 非豁免卡合计 ≤230；本卡预算 11 积分（轻量文档档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。另存 v6 不改 v5；不改 jsonl、不产包。

## 七、完成报告
`D:\work\05\repo\docs\TASK-350-H_完成报告.md`（500-600 字；贴字节数与登记行；「遗留/未做」段写：S279/S280 为跨线候选、目录 id 仍占位）。
