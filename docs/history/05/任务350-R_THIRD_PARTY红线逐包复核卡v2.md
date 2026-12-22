# 任务350-R_THIRD_PARTY红线逐包复核卡v2（350-R · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 350-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
对 05 侧全部 60 个设备包（含 apple-ii/apple-iie 两包转正）逐包复核 THIRD_PARTY 三件套（`THIRD_PARTY.md` + `encyclopedia.md` + `annotations\annotations.json`）齐备性，并抽查红线口径命中（新增 apple-ii/apple-iie ROM 红线）。只复核不改包。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\content\` 全包实扫（60 包：游戏机 46 + 家电外设 12 + apple-ii/apple-iie 2）
2. `D:\work\历史任务\05\任务340-T_新产包过闸复核与反链终检卡.md`（340 轮红线口径母本）
3. `D:\work\05\repo\docs\345R_THIRD_PARTY复核.md`（345-R 产出，复核母本）
4. `D:\work\05\repo\docs\research\emu-eco\03_街机ROM_BIOS清单级引用.md`（FR-E3 口径出处）

## 三、交付物
`D:\work\05\repo\docs\350R_THIRD_PARTY复核.md`（>2000 字节）：
1. 60 包逐包三件套存在性复核表（包 id/THIRD_PARTY.md/encyclopedia.md/annotations.json 各列 ✅/❌）；
2. 红线口径抽查命中：沿用 345-R 五包（defender/qbert FR-E3、G&W 内置固化 ROM 不随附、Game Gear 卡带 FR-E3、modem 无介质声明）+ 新增 apple-ii/apple-iie（Monitor ROM/Applesoft BASIC FR-E3 不入库不下载）；
3. 结论：60/60 三件套齐备、0 缺件（apple-ii/apple-iie 转正后补足）；只复核不改包声明。

## 四、验收证据要求
贴命令与日志（只读 PowerShell）：
1. 逐包 Test-Path 三件套枚举输出（示例：`Get-ChildItem "D:\work\05\repo\content" -Directory | ForEach-Object { $p=$_.FullName; "$($_.Name) THIRD_PARTY=$(Test-Path "$p\THIRD_PARTY.md") ENCY=$(Test-Path "$p\encyclopedia.md") ANN=$(Test-Path "$p\annotations\annotations.json")" }`）；
2. 贴输出尾部 + 结论行（60/60、0 缺件）+ 交付物字节数（>2000）。

## 五、积分上限
本轮 350-A~T 非豁免卡合计 ≤230；本卡预算 13 积分（轻量文档档）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。只复核不改包：不改 THIRD_PARTY.md、不改 jsonl。

## 七、完成报告
`D:\work\05\repo\docs\TASK-350-R_完成报告.md`（500-600 字；贴命令输出与结论；「遗留/未做」段写：缺件/口径偏差项留待统筹裁决）。
