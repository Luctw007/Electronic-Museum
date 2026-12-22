# 任务350-I_apple-ii序列总索引v6（350-I · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 350-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
把 apple-ii 序列总索引滚动至 v6：沿用 v5（345-F 产出，43 号），补登记 350 轮新卡（家电外设谱系续_350O、通信外设谱系续_350P）及 apple-ii/apple-iie 转正登记，复核 done 数（家电外设 12 台不变 + apple-ii/apple-iie 两包转正另记）。只增不改，另存 v6 不改 v5。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\docs\research\apple-ii\43_apple-ii序列总索引_v5.md`（母本）
2. `D:\work\05\repo\docs\research\apple-ii\家电外设谱系续_350O.md`（350-O 产出）
3. `D:\work\05\repo\docs\research\apple-ii\通信外设谱系续_350P.md`（350-P 产出）
4. `D:\work\05\repo\content\apple-ii\encyclopedia.md`、`content\apple-iie\encyclopedia.md`（350-B/C 转正产出，登记引用）
5. `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`（外设 done 实测）

## 三、交付物
`D:\work\05\repo\docs\research\apple-ii\44_apple-ii序列总索引_v6.md`（>1500 字节）：
1. v5 全量沿用（10-43 号全部登记）；
2. 新增登记 350 轮两卡：家电外设谱系续_350O、通信外设谱系续_350P；
3. 转正登记：apple-ii（1977）、apple-iie（1983）两遗留包补 encyclopedia.md 转正（归属 05 线，目录 id 待统筹回填、不 allocate）；
4. done 实测滚动复核：家电外设 12 台不变（5 家电 + 7 外设，逐台 device_id 列出）；
5. v5→v6 变更说明；另存 v6 不改 v5。

## 四、验收证据要求
贴交付物字节数（>1500）+ 两卡登记行 + 转正登记行 + 外设 12 台复核行。命令示例（只读）：
`Get-Item "D:\work\05\repo\docs\research\apple-ii\44_apple-ii序列总索引_v6.md" | Select-Object Name,Length`

## 五、积分上限
本轮 350-A~T 非豁免卡合计 ≤230；本卡预算 11 积分（轻量文档档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。另存 v6 不改 v5；不改 jsonl、不产包、不 allocate。

## 七、完成报告
`D:\work\05\repo\docs\TASK-350-I_完成报告.md`（500-600 字；贴字节数与登记行；「遗留/未做」段写：apple-ii/apple-iie 目录 id 待统筹回填、350-F 家电候选仅登记未产包）。
