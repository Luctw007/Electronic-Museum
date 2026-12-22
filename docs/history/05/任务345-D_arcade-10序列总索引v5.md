# 任务345-D_arcade-10序列总索引v5（345-D · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 345-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
把 arcade-10 序列总索引滚动至 v5：沿用 v4（340-P 产出），补登记 345 轮 arcade-10 新卡（街机基板谱系续、展签资材增量），并复核 done 数不变。只增不改，另存 v5 不改 v4。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\docs\research\arcade-10\arcade-10序列总索引_v4.md`（母本）
2. `D:\work\05\repo\docs\research\arcade-10\街机基板谱系续_345H.md`（345-H 产出，如已落）
3. `D:\work\05\repo\docs\research\arcade-10\街机展签资材增量_345O.md`（345-O 产出，如已落）
4. `D:\work\05\repo\docs\catalog\游戏机与手持大类_目录_v2.jsonl`（G-AC done 实测）

## 三、交付物
`D:\work\05\repo\docs\research\arcade-10\arcade-10序列总索引_v5.md`（>1500 字节）：
1. v4 全量沿用（预研/准备/产包/索引链）；
2. 新增登记 345 轮两卡：街机基板谱系续_345H、街机展签资材增量_345O；
3. done 实测滚动复核：G-AC 17 台不变（经典名作线 12 台 + 基板线 5 台，逐台 device_id 列出）；
4. v4→v5 变更说明；另存 v5 不改 v4。

## 四、验收证据要求
贴交付物字节数（>1500）+ 两卡登记行 + G-AC 17 台复核行。命令示例（只读）：
`Get-Item "D:\work\05\repo\docs\research\arcade-10\arcade-10序列总索引_v5.md" | Select-Object Name,Length`

## 五、积分上限
本轮 345-A~T 合计 ≤230；本卡预算 11 积分（轻量文档档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。另存 v5 不改 v4；不改 jsonl、不产包。

## 七、完成报告
`D:\work\05\repo\docs\TASK-345-D_完成报告.md`（500-600 字；贴字节数与登记行；「遗留/未做」段写：345-P 街机基板候选仅登记未产包）。
