# TASK-350-H 完成报告（350-H · console-batch2 序列总索引 v6）

## 1. 交付物与字节数

`docs/research/console-batch2/43_console-batch2序列总索引_v6.md` 已落盘，字节数（只读）：**2228**（目标 >1500）。

## 2. 三卡登记行与 G-HH 11 台复核行

- 三卡登记行：S279_MacintoshII研究卡、S280_中华学习机短卡、掌机谱系续_350M。
- G-HH 11 台复核行：game-and-watch、game-boy、game-gear、game-boy-color、neo-geo-pocket-color、wonderswan、gba、nintendo-ds、psp、nintendo-3ds、psvita（逐台 device_id，11 台不变）。
- v5→v6 变更说明行：新增三卡登记、G-HH 11 台不变、另存 v6 不改 v5。

## 3. 执行说明

以 `42_console-batch2序列总索引_v5.md`（00-42 号）为母本，补登 350 轮三卡，done 实测以目录 jsonl 实扫为准（G-HH 11 台不变）。另存 v6 不改 v5。

## 4. 红线自检

纯索引；不产包、不改 jsonl；未下载 ROM/BIOS/二进制/贴图；另存 v6 不改 v5；只改 `D:\work\05\`。

## 5. 遗留/未做

S279/S280 为跨线候选、目录 id 仍占位（C-PC-0000xx，不 allocate）。
