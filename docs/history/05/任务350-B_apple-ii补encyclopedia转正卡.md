# 任务350-B_apple-ii补encyclopedia转正卡（350-B · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 350-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
统筹已裁决 apple-ii 归属 05 线。本卡为遗留包 `apple-ii` 补写缺失的 encyclopedia.md（≥2500 汉字），跑 validate 至 FAIL 0，完成三件套（THIRD_PARTY.md + encyclopedia.md + annotations/annotations.json）转正。只补这一份文档，不动包内其他文件。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\content\apple-ii\THIRD_PARTY.md`、`meta.json`（S01–S13 来源、1977、Apple II、6502、category computer 母本事实）
2. `D:\work\05\repo\content\apple-iie\encyclopedia.md`（05 线百科体例母本，八节 + 技术档案速览表 + [Sxx] 引用标注）
3. `D:\work\02\repo\tools\validate\validate.py`（R-091 THIRD_PARTY 三件套规则，FAIL 0 目标）
4. `D:\work\05\repo\docs\TASK-345-R_完成报告.md`（ENC_MISSING=apple-ii 原文）

## 三、交付物
`D:\work\05\repo\content\apple-ii\encyclopedia.md`（≥2500 汉字），八节体例：
1. **概述与历史地位**：1977 西岸计算机展、沃兹尼亚克、1977 三巨头、VisiCalc 电子表格；
2. **开放架构**：八个 50 针扩展槽、第三方生态、与 IBM PC 开放之路对照；
3. **Disk II 软驱与存储**：5.25 英寸软盘、140 KB/盘、Apple DOS；
4. **8 位 6502 平台**：6502 处理器、Integer BASIC、彩色图形；
5. **技术档案速览表**：发布/CPU/内存/显示/存储/定位逐项 + [Sxx] 来源标注；
6. **历史评价与遗产**：教育/商用市场、Apple v. Franklin 判例、仿制机影响；
7. **ROM/固件红线**：Monitor ROM/Integer BASIC 受版权保护，不入库不下载、仅清单级引用（对齐 FR-E3）；
8. 全部史实标「需核实」或 [Sxx] 来源；尾部声明「本包未含任何 ROM/固件/磁盘镜像」。

## 四、验收证据要求
补 encyclopedia 产包类卡：跑 `python D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\apple-ii`，要求 **FAIL 0**（R-091 三件套 PASS）；另贴汉字数（≥2500）与 `Get-Item` 字节数；贴命令输出尾部。

## 五、积分上限
本卡为补 encyclopedia 的产包类卡，**产包豁免 ≤400**；本卡预算 20 积分（注明「产包豁免」）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。只新增 encyclopedia.md 一个文件，不改 meta.json/runtime.json/THIRD_PARTY.md/annotations。

## 七、完成报告
`D:\work\05\repo\docs\TASK-350-B_完成报告.md`（500-600 字；贴 validate 输出 FAIL 0 + 汉字数/字节数；「遗留/未做」段写：apple-ii 目录 id 与 done 归属待统筹回填，转正登记见 350-Q）。
