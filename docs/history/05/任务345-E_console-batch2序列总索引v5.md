# 任务345-E_console-batch2序列总索引v5（345-E · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 345-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
把 console-batch2 序列总索引滚动至 v5：沿用 v4（340-Q 产出，41 号），补登记 345 轮新卡（S277/S278、掌机谱系续、键位速查新日期版），复核 done 数不变。只增不改，另存 v5 不改 v4。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\docs\research\console-batch2\41_console-batch2序列总索引_v4.md`（母本）
2. `D:\work\05\repo\docs\research\console-batch2\S277_Atari1040ST研究卡.md`（345-B 产出）
3. `D:\work\05\repo\docs\research\console-batch2\S278_CommodoreAmiga3000短卡.md`（345-C 产出）
4. `D:\work\05\repo\docs\research\console-batch2\掌机谱系续_345G.md`（345-G 产出）
5. `D:\work\05\repo\docs\research\console-batch2\游戏机键位速查卡_20261203.md`（345-M 产出）
6. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-HH done 实测）

## 三、交付物
`D:\work\05\repo\docs\research\console-batch2\42_console-batch2序列总索引_v5.md`（>1500 字节）：
1. v4 全量沿用（00-41 号全部登记）；
2. 新增登记 345 轮四卡：S277_Atari1040ST研究卡、S278_CommodoreAmiga3000短卡、掌机谱系续_345G、游戏机键位速查卡_20261203；
3. done 实测滚动复核：G-HH 11 台不变（逐台 device_id：game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita）；
4. v4→v5 变更说明；另存 v5 不改 v4。

## 四、验收证据要求
贴交付物字节数（>1500）+ 四卡登记行 + G-HH 11 台复核行。命令示例（只读）：
`Get-Item "D:\work\05\repo\docs\research\console-batch2\42_console-batch2序列总索引_v5.md" | Select-Object Name,Length`

## 五、积分上限
本轮 345-A~T 合计 ≤230；本卡预算 11 积分（轻量文档档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。另存 v5 不改 v4；不改 jsonl、不产包。

## 七、完成报告
`D:\work\05\repo\docs\TASK-345-E_完成报告.md`（500-600 字；贴字节数与登记行；「遗留/未做」段写：S277/S278 为跨线候选、目录 id 仍占位）。
