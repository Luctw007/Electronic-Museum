# TASK-399-E 完成报告（台本 409 号 · 大型机小型机厅导览台本 v11）

## 一、交付物
新增 `docs/experience/design/409_大型机小型机厅导览台本v11.md`（母本 391 号 v10，391 原文不覆盖），字节数 **8281**。

## 二、变更摘要
1. 卷首元数据滚动：任务 394-E→399-E，上游母本 373→391 号，日期 2026-12-24，版本 v10→v11。
2. §5 两厅五包 runtime 三次复测改为新单目录 `content/` 路径重读：五包 emulator/output_sinks/input_map 动作数/assemblies 件数与 v10 全同值；唯一差异为 pdp8 `assemblies` 由「—」补实为 5 文件（补实非漂移）。
3. 登记路径重构：旧 `03\repo\content`(42) + `05\repo\content`(60) 并为单目录 `content/`（104 包），§5 包目录改指新路径。
4. §7 包面口径由「42 包」抬为「104 包单目录面」，三件新包处置结论不变。
5. §8 遗留扩为 AC1~AC9（新增 pdp8 assemblies、路径重构两项）。

变更段节选（§5 表 PDP-8 行）：「站 2 PDP-8，`content/pdp8`，emulator=simh-pdp8，… assemblies 件文件数 5（v10 记「—」，本轮补实）」。

## 三、复测方法
只读打开 `content/<包>/runtime.json` 比对 emulator / output_sinks / input_map 四字段，件数按 `assemblies/` 目录文件个数计数；五包逐一与 v10 对格。全程未改源文件、未联网、未触碰 D:/work。

## 四、遗留/未做
- 两厅既有站口播仍未重写（受 T1/T2 未触发制约），未做。
- 过渡口播/时代叙事彩排勾位仍 [待实机]，未做实机回填。
- 「分时几十人」史实来源仍 [需核实]，未补源去标。
- 未做 git 操作、未下载二进制/ROM/贴图、未搬运 IP 专属标志。

## 五、漂移回写
任务书交付物路径 `D:/work/04/repo/docs/design/409_...md` 已按路径映射译为 `D:/Electronic Museum/docs/experience/design/409_...md`。交付物无内容漂移，仅目录路径随新结构调整。

## 六、备注
pdp8 assemblies 补实与 406/408 号同源登记并互引同步；22/88 号既有站口播本卡未重抄、未改动，仍沿用原站位账，防两处站账打架。
