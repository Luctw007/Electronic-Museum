# TASK-350-C 完成报告（350-C · apple-iie 复核补齐 encyclopedia 转正卡）

## 1. 交付物与验收

`content/apple-iie/encyclopedia.md` 已复核并补齐（原 78 行百科保留，新增「九、ROM/固件红线」小节 + 尾部声明）。

- 汉字数：**2677**（≥2500）；字节数：**11021**。
- validate 输出尾部（`python D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\apple-iie`）：

```
PASS  R-091  THIRD_PARTY.md   THIRD_PARTY 行三件套（分档+URL+日期）合法
------------------------------------------------------------------------------
总计 80 条：PASS 80，FAIL 0
```

## 2. 执行说明

统筹裁决 apple-iie 归属 05 线。复核既有 78 行百科（八节：概述/长寿产品线/教育市场/开放架构/6502 归宿/技术档案速览/存储与软件/历史评价），史实据 `meta.json` 来源 S116/S117/S118/S-MAME 标注，已达标无需重写。补齐两处：① 显式「ROM/固件红线」小节（Monitor ROM / Applesoft BASIC 不入库不下载，FR-E3）；② 尾部声明「本包未含任何 ROM/固件/磁盘镜像」。未改包内其他文件。

## 3. 红线自检

只改 encyclopedia.md 一个文件，未改 meta.json / runtime.json / THIRD_PARTY.md / annotations；未下载 ROM/BIOS/二进制/贴图；只改 `D:\work\05\`；零联网。

## 4. 遗留/未做

apple-iie 目录 id 与 done 归属待统筹回填，转正登记见 350-Q。
