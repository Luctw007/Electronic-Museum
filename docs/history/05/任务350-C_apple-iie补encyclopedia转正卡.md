# 任务350-C_apple-iie补encyclopedia转正卡（350-C · 05 游戏机线·轻量）

> 适用账号：05 执行账号（WorkBuddy，VM3）。本轮 350-A~T 共 20 卡，由统筹（dsh）发布。轻量线：只增不改、零联网。

## 一、目标
统筹已裁决 apple-iie 归属 05 线。本卡为遗留包 `apple-iie` 复核/补齐 encyclopedia.md 至 ≥2500 汉字，跑 validate 至 FAIL 0，完成三件套转正。注意：该包已存在一份 78 行百科（引 [S116][S117]），本卡先复核是否达标，达标则保留、缺漏则补齐，不改包内其他文件。

## 二、前置（先读，绝对路径）
1. `D:\work\05\repo\content\apple-iie\encyclopedia.md`（既有 78 行百科，复核母本）
2. `D:\work\05\repo\content\apple-iie\meta.json`（S116–S118、S-MAME 来源、1983、6502、category personal）
3. `D:\work\02\repo\tools\validate\validate.py`（R-091 三件套，FAIL 0 目标）
4. `D:\work\05\repo\docs\TASK-345-Q_完成报告.md`（ORPHAN=apple-ii,apple-iie 原文）

## 三、交付物
`D:\work\05\repo\content\apple-iie\encyclopedia.md`（复核/补齐至 ≥2500 汉字）：
1. 既有八节（概述/长寿产品线/教育市场/开放架构/6502 归宿/技术档案速览/存储与软件/历史评价）逐节复核；
2. 汉字数不足 2500 处据 meta.json 事实补齐；史实标「需核实」或 [Sxx] 来源；
3. ROM 红线显式：Monitor ROM/Applesoft BASIC 受版权保护，不入库不下载、仅清单级引用；
4. 尾部声明「本包未含任何 ROM/固件/磁盘镜像」。

## 四、验收证据要求
补 encyclopedia 产包类卡：跑 `python D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\apple-iie`，要求 **FAIL 0**；另贴汉字数（≥2500）与字节数；贴命令输出尾部。

## 五、积分上限
本卡为补 encyclopedia 的产包类卡，**产包豁免 ≤400**；本卡预算 15 积分（注明「产包豁免」；既有百科为主、以复核补齐为主）。

## 六、红线
只改 `D:\work\05\`；不下载 ROM/BIOS/二进制/贴图——只清单级引用；内置固化 ROM 只标注不随附；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。只改 encyclopedia.md 一个文件，不改 meta.json/runtime.json/THIRD_PARTY.md/annotations。

## 七、完成报告
`D:\work\05\repo\docs\TASK-350-C_完成报告.md`（500-600 字；贴 validate 输出 FAIL 0 + 汉字数/字节数；「遗留/未做」段写：apple-iie 目录 id 与 done 归属待统筹回填，转正登记见 350-Q）。
