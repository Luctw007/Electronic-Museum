# TASK-350-B 完成报告（350-B · apple-ii 补 encyclopedia 转正卡）

## 1. 交付物与验收

`content/apple-ii/encyclopedia.md` 已落盘（八节体例：概述/开放架构/Disk II 存储/6502 平台/技术档案速览/历史评价/ROM 红线/尾部声明）。

- 汉字数：**2546**（≥2500）；字节数：**10647**。
- validate 输出尾部（`python D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\apple-ii`）：

```
PASS  R-091  THIRD_PARTY.md   THIRD_PARTY 行三件套（分档+URL+日期）合法
------------------------------------------------------------------------------
总计 272 条：PASS 272，FAIL 0
```

## 2. 执行说明

统筹裁决 apple-ii 归属 05 线后，为遗留包 `apple-ii` 补写缺失的 encyclopedia.md（该包原缺 encyclopedia.md，见 345-R ENC_MISSING=apple-ii）。八节体例对齐 `apple-iie/encyclopedia.md`，史实据 `meta.json` 来源 S01–S13（S01 Wikipedia / S02 参考手册 / S05 CHM / S06 DOS 源码 / S07 MAME Driver / S08 MAME 源码 / S09 AppleWin / S11 Franklin 判例 / S12 RetroTech / S13 MacDB）标注 [Sxx]；ROM 红线显式（Monitor ROM / Integer BASIC FR-E3 不入库不下载）；尾部声明「本包未含任何 ROM/固件/磁盘镜像」。

## 3. 红线自检

只新增 encyclopedia.md 一个文件，未改 meta.json / runtime.json / THIRD_PARTY.md / annotations；未下载 ROM/BIOS/二进制/贴图；只改 `D:\work\05\`；零联网。

## 4. 遗留/未做

apple-ii 目录 id 与 done 归属待统筹回填，转正登记见 350-Q。
