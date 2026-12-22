# 任务345-F_apple-ii序列总索引v5（345-F · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 345-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
把 apple-ii 序列总索引滚动至 v5：沿用 v4（340-R 产出，42 号），补登记 345 轮新卡（家电外设谱系续、通信外设谱系续），复核 done 数不变。只增不改，另存 v5 不改 v4。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\docs\research\apple-ii\42_apple-ii序列总索引_v4.md`（母本）
2. `D:\work\05\repo\docs\research\apple-ii\家电外设谱系续_345I.md`（345-I 产出）
3. `D:\work\05\repo\docs\research\apple-ii\通信外设谱系续_345J.md`（345-J 产出）
4. `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`（外设 done 实测）

## 三、交付物
`D:\work\05\repo\docs\research\apple-ii\43_apple-ii序列总索引_v5.md`（>1500 字节）：
1. v4 全量沿用（10-42 号全部登记）；
2. 新增登记 345 轮两卡：家电外设谱系续_345I、通信外设谱系续_345J；
3. done 实测滚动复核：家电外设 12 台不变（5 家电 dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv + 7 外设 apple-ii-joystick、apple-ii-gamepad、dial-up-modem、crt-monitor、monochrome-monitor、floppy-drive-525、dot-matrix-printer）；
4. v4→v5 变更说明；另存 v5 不改 v4。

## 四、验收证据要求
贴交付物字节数（>1500）+ 两卡登记行 + 外设 12 台复核行。命令示例（只读）：
`Get-Item "D:\work\05\repo\docs\research\apple-ii\43_apple-ii序列总索引_v5.md" | Select-Object Name,Length`

## 五、积分上限
本轮 345-A~T 合计 ≤230；本卡预算 11 积分（轻量文档档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。另存 v5 不改 v4；不改 jsonl、不产包。

## 七、完成报告
`D:\work\05\repo\docs\TASK-345-F_完成报告.md`（500-600 字；贴字节数与登记行；「遗留/未做」段写：345-P 家电/通信候选仅登记未产包）。
