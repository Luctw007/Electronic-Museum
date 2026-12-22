# TASK-350-R 完成报告（350-R · THIRD_PARTY 红线逐包复核卡 v2）

## 1. 交付物与字节数

`docs/350R_THIRD_PARTY复核.md` 已落盘，字节数（只读）：**2206**（目标 >2000）。

## 2. 命令输出与结论

- 命令输出（只读 PowerShell，实测）：`TOTAL_PACKAGES=60`、`TP_MISSING=`（空）、`ENC_MISSING=`（空）、`ANN_MISSING=`（空）、`ALL_THREE_OK_COUNT=60`。
- 结论：**60/60 三件套齐备、0 缺件**；红线口径抽查七包全命中（345-R 五包 + 新增 apple-ii/apple-iie ROM 红线）。

## 3. 执行说明

较 345-R（当时 ENC_MISSING=apple-ii，ALL_THREE_OK=59）的变化：apple-ii 经 350-B 补 encyclopedia.md、apple-iie 经 350-C 复核补齐后，两遗留包转正、三件套补齐，现 60/60 全齐。红线抽查新增 apple-ii（Monitor ROM/Integer BASIC FR-E3 + Franklin 判例）、apple-iie（Monitor ROM/Applesoft BASIC FR-E3）。

## 4. 红线自检

只复核不改包：未改 THIRD_PARTY.md、未改 jsonl、未改任何包文件；未下载 ROM/BIOS/二进制/贴图；只改 `D:\work\05\`；零联网。

## 5. 遗留/未做

缺件/口径偏差项留待统筹裁决（本轮 0 缺件，无在途偏差）。
